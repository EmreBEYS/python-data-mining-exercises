import numpy as np
import matplotlib.pyplot as plt
from exercises.visualization import gallery


def test_gallery_exports_and_correlation(tmp_path):
    paths, correlation = gallery(tmp_path / 'figures')
    assert set(paths) == {'line', 'bar', 'histogram', 'scatter', 'box', 'correlation', 'heatmap'}
    for path in paths.values():
        assert path.read_bytes().startswith(b'\x89PNG\r\n\x1a\n')
        assert path.stat().st_size > 1000
    np.testing.assert_allclose(np.diag(correlation), 1)
    np.testing.assert_allclose(correlation, correlation.T)
    assert correlation.loc['x', 'square'] > .97
    assert not plt.get_fignums()
