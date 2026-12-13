"""Independent numeric comparison and paired Monte Carlo contrasts (NumPy).

No target code is imported. Use compare on aligned dense real arrays. For paired
estimates give two mappings from unique independent replication IDs to scalars
or entire rows. Positive deltas mean candidate minus baseline.
"""
from collections.abc import Mapping
import math
import numpy as np


def _real(x):
    if np.ma.isMaskedArray(x):
        raise ValueError("Check missingness masks separately before comparing.")
    a = np.asarray(x)
    if a.dtype.kind not in "biuf":
        raise TypeError("Use real numeric arrays, or compare categories separately.")
    if a.size == 0:
        raise ValueError("An empty sample supplies no verification evidence.")
    return a


def _first(mask):
    return [int(i) for i in np.unravel_index(int(np.argmax(mask)), mask.shape)]


def compare(expected, observed, *, atol=0.0, rtol=0.0):
    """Check every element against atol + rtol*abs(expected), no broadcasting.

    Integer/boolean arrays on both sides require exact equality. Check matched
    key sets, units, masks and semantics separately. first_index is zero based.
    """
    if not all(math.isfinite(t) and t >= 0 for t in (atol, rtol)):
        raise ValueError("Tolerances must be finite and nonnegative.")
    a, b = _real(expected), _real(observed)
    out = dict(expected_shape=list(a.shape), actual_shape=list(b.shape),
               expected_dtype=str(a.dtype), actual_dtype=str(b.dtype))
    if a.shape != b.shape:
        return dict(out, status="FAIL", reason="shape")
    invalid = ~(np.isfinite(a) & np.isfinite(b))
    if np.any(invalid):
        return dict(out, status="FAIL", reason="nonfinite",
                    n_failed=int(np.sum(invalid)), first_index=_first(invalid))
    if a.dtype.kind in "biu" and b.dtype.kind in "biu":
        if atol or rtol:
            raise ValueError("Use exact equality for discrete fields.")
        # Python integers avoid unsigned subtraction and signed promotion loss.
        delta = np.abs(a.astype(object) - b.astype(object))
        fail = np.asarray(delta != 0)
        peak = int(np.max(delta))
    else:
        for v in (a, b):
            if v.dtype.kind in "iu" and (int(v.min()) < -(2**53) or int(v.max()) > 2**53):
                raise ValueError("Compare large integer identifiers exactly.")
        x, y = (np.asarray(z, dtype=np.result_type(a.dtype, b.dtype, np.float64))
                for z in (a, b))
        with np.errstate(over="raise", invalid="raise"):
            delta = np.abs(x - y)
            fail = delta > atol + rtol * np.abs(x)
        peak = float(np.max(delta))
    out.update(status="FAIL" if np.any(fail) else "PASS", n_failed=int(np.sum(fail)),
               max_abs_error=peak, atol=float(atol), rtol=float(rtol))
    if np.any(fail):
        idx = _first(fail)
        out.update(first_index=idx, expected=str(a[tuple(idx)]), actual=str(b[tuple(idx)]))
    return out


def _aligned(base, candidate, minimum):
    if not isinstance(base, Mapping) or not isinstance(candidate, Mapping):
        raise TypeError("Pass ID-keyed mappings, with one independent unit per ID.")
    if len(base) < minimum or base.keys() != candidate.keys():
        raise ValueError("Need matching ID sets with at least %d pairs." % minimum)
    def stack(data):
        rows = [data[k] for k in base]
        if any(np.ma.isMaskedArray(row) for row in rows):
            raise ValueError("Account for missing measurements before pairing.")
        a = _real(rows)
        if a.dtype.kind in "iu" and (int(a.min()) < -(2**53) or int(a.max()) > 2**53):
            raise ValueError("Center large integer outcomes exactly before float conversion.")
        if not np.isfinite(a).all():
            raise ValueError("Nonfinite observation in paired sample.")
        with np.errstate(over="raise", invalid="raise"):
            return a.astype(float)
    a, b = stack(base), stack(candidate)
    if a.shape != b.shape:
        raise ValueError("Reduce different path lengths to comparable endpoints first.")
    return a, b


def paired_mean(base, candidate):
    """Return a mean contrast and its MCSE for iid paired scalar endpoints."""
    a, b = _aligned(base, candidate, 2)
    if a.ndim != 1:
        raise ValueError("Reduce to one scalar per independent run before paired_mean.")
    with np.errstate(over="raise", invalid="raise"):
        diff = b - a
        return dict(n=len(a), delta=float(diff.mean()),
                    mcse=float(diff.std(ddof=1) / math.sqrt(len(a))))


def paired_jackknife(base, candidate, statistic):
    """Delete identical IDs in each arm for a smooth scalar statistic.

    Uses O(n) evaluations, often O(n^2) work. Statistic receives rows stacked
    along axis 0. Returns original plug-in contrast and delete-pair MCSE.
    """
    a, b = _aligned(base, candidate, 3)
    def evaluate(x):
        v = _real(statistic(x))
        if v.ndim or not np.isfinite(v):
            raise ValueError("Expected a finite scalar statistic.")
        return float(v)
    n = len(a)
    def contrast(x, y):
        d = evaluate(y) - evaluate(x)
        if not math.isfinite(d):
            raise ValueError("Nonfinite contrast.")
        return d
    with np.errstate(over="raise", invalid="raise"):
        full = contrast(a, b)
        loo = np.array([contrast(np.delete(a, i, axis=0), np.delete(b, i, axis=0))
                        for i in range(n)])
        return dict(n=n, delta=full, mcse=float(loo.std(ddof=0) * math.sqrt(n-1)))
