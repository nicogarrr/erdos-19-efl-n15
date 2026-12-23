# Un quinteto: tres pesadas (5,2,3)

Exactamente tres filas pesadas de tamaños 5, 2 y 3; las otras dos son vacías o solitarias. El quinteto es único, las demás líneas tienen tamaño a lo sumo cuatro y se permiten líneas puras largas arbitrarias.

## Prerrequisitos

Use el apéndice `(5,3,3)` (`f1_533_para_reclamaciones.zip`, SHA-256 `5f7cf1ceee3301c939cfedc1756c734b02e72184f2d71ee0b1ecbaed1baf23d0`) y la cadena indicada allí para reconstruir `bank-533.txt`, SHA-256 `5daf81a946b3ad78563a17aa9ffe4ebec7e0735758e2d01ad0d927973b3729c9`. El catálogo exterior, `f1_isolated_verify.py` y los automorfismos certificados proceden de esa misma cadena; no se duplican en este ZIP.

Ejecute `sha256sum -c SHA256SUMS-523` y siga `f1_523_proof.md`, con Python 3 sin `-O` y GNU C++17. El suplemento consta de 96 y 32 variantes verificables. Los bancos reconstruidos tienen SHA-256 `f534d66c048022b82a3071cf0502c6b08cba4622dcae8b9ee2127d9e4f0c5364` para `bank-523-v1.txt` y `a2d7b0aec5d16166562188302c547235279afb4cdde135b11aa44aaf868bc3fc` para `bank-523-v2.txt`.

El recibo original (SHA-256 `6676535f1e7408a2b714088daa773c19b6bce304ef05eeab6d2dde19d7ab7ca8`) cubre seis intervalos: 4.919 núcleos, 28.389 representantes de grupos de cinco y cero fallos. No se afirma el resultado para perfiles vecinos.
