# G01 Trial 01 S09・B05・T3 準備の実行証跡

[審査・事前登録案](023_G01_Trial01_independent_S09_B05_T3_preregistration.md) · [対象パスと blob 照合](023_G01_Trial01_S09_inventory.json)

## 実行方法

Repository root は `/mnt/wsl/workspace/repositories/causal-atelier`。Pilot は `src` と `tests` の Git tree を固定候補に照合し、Python 3.12、クリーンな主ツリーで実行した。下の再現コードを指定の一時パスに保存して、リポジトリ直下で実行する。ソースは補足 T2 と設計計算専用。数値計算は SciPy で片側境界の計数と設計仮定下の exact binomial 通過確率を算出する。正式 T3 は実行していない。

```sh
python3 /tmp/e11-g01-s09-inventory.py docs/wiki/develop_memo/_work/20261024_ENH-E11_causal_lifecycle_cli_expansion
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src MPLCONFIGDIR=/tmp/e11-271-review-mpl OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python /tmp/e11-g01-s09-oracle.py
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src MPLCONFIGDIR=/tmp/e11-271-review-mpl OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 E11_DEPTH=0 .venv/bin/python -u /tmp/e11-g01-s09-pilot.py warm
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src MPLCONFIGDIR=/tmp/e11-271-review-mpl OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 E11_DEPTH=0 .venv/bin/python -u /tmp/e11-g01-s09-pilot.py cold
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src MPLCONFIGDIR=/tmp/e11-271-review-mpl OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 E11_DEPTH=-1 .venv/bin/python -u /tmp/e11-g01-s09-pilot.py warm
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src MPLCONFIGDIR=/tmp/e11-271-review-mpl OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 E11_DEPTH=-1 .venv/bin/python -u /tmp/e11-g01-s09-pilot.py cold
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src MPLCONFIGDIR=/tmp/e11-271-review-mpl OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 E11_DEPTH=-1 .venv/bin/python -u /tmp/e11-g01-s09-pilot.py null
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src MPLCONFIGDIR=/tmp/e11-271-review-mpl OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python /tmp/e11-g01-s09-r.py
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src MPLCONFIGDIR=/tmp/e11-271-review-mpl OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m pytest -q -p no:cacheprovider \
  tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py::test_real_backend_empty_graph_against_independent_empty_dag \
  tests/enhancement/enh_e11/g01/integration/test_local_publication.py::test_real_publish_reader_and_equal_value_decision \
  tests/product/test_enh_e4_g07_p03_cli_boundary.py
```

一覧で `depth` キーのない出力は探索深さ0の初回記録。再現コードは深さ指定・null対照追加後の版。深さ0と−1の同一 DGP/n/CI の warm 標本は同一 stream を使い、paired 対照として比較した。null 対照の出力に含まれる空集合への vacuous recall は評価対象外。cold の p95 は各セル4回の観測で算出しており、T3 予測では余裕を見込む。CPU は親プロセスの process time と worker 子の user/system time の差分、RSS は各プロセス区分の peak。T3 用 runner の監視・停止・manifest 機能は承認後に実行前確認を要する。

### 環境

- Git source/test tree は `de1421ebc1899ce1d46c24ead6ddefe32b7a1c12` / `ceeba201e33bf82a885939636234a0f0d58e832e`。
- Lock blob は `2b83110e86b26b7969fbddf8f98a727370ae19f7`、SHA-256 は `1d92a472fc3c750c90458a40ae5a09ba3feefbd3d99eee61b0cdbff00d31cffb`。
- Linux WSL2 ext4、Intel i5-1235U、CPU affinity 12、Python 3.12.16、NumPy 2.2.6、SciPy 1.13.1、causal-learn 0.1.4.8。BLAS/OMP/MKL threads=1。FCI 実測 ABI signature SHA-256 `fb317b20b82d6490b5765b808de14b8847157b10698cd34683e47eba0b63f5d1`。

## 補足 T2 深さ−1、18セル

```text
Gaussian oracle O ['2', '2', '0', '-3/7', '3', '3']
Gaussian oracle L ['6', '6', '0', '-18/19', '3', '3']
Gaussian oracle M ['2', '2/21', '4', '0', '10', '2']
Discrete oracle O mass ['9/40', '1/8', '1/40', '1/8', '1/8', '1/40', '1/8', '9/40'] determinants {'(0, 1, None)': '1/10', '(0, 1, 0)': '1/40', '(0, 1, 1)': '1/40', '(0, 2, None)': '0', '(0, 2, 0)': '-1/100', '(0, 2, 1)': '-1/100', '(1, 2, None)': '1/10', '(1, 2, 0)': '1/40', '(1, 2, 1)': '1/40'}
Discrete oracle L mass ['43/200', '23/200', '7/200', '27/200', '27/200', '7/200', '23/200', '43/200'] determinants {'(0, 1, None)': '2/25', '(0, 1, 0)': '1/50', '(0, 1, 1)': '1/50', '(0, 2, None)': '0', '(0, 2, 0)': '-1/125', '(0, 2, 1)': '-1/125', '(1, 2, None)': '1/10', '(1, 2, 0)': '1/40', '(1, 2, 1)': '1/40'}
Discrete oracle M mass ['81/200', '9/200', '1/200', '9/200', '9/200', '1/200', '9/200', '81/200'] determinants {'(0, 1, None)': '1/5', '(0, 1, 0)': '9/500', '(0, 1, 1)': '9/500', '(0, 2, None)': '4/25', '(0, 2, 0)': '0', '(0, 2, 1)': '0', '(1, 2, None)': '1/5', '(1, 2, 0)': '9/500', '(1, 2, 1)': '9/500'}
ENV Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.43 3.12.16 numpy 2.2.6 cpu affinity 12 OPENBLAS 1 OMP 1 ABI FciRuntimeObservation(distribution_version='0.1.4.8', api_signature_hash='fb317b20b82d6490b5765b808de14b8847157b10698cd34683e47eba0b63f5d1', reason=None)
{"child_peak_kib": 218756, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 94, "empty": 0, "exact_pag": 94, "exact_skeleton": 94, "false_positive": 6, "fn": 0, "fp": 6, "precision_one": 94, "recall_one": 100, "tp": 200}, "cpu_max": 0.8853510910000004, "cpu_p50": 0.005658264999999663, "cpu_p95": 0.007443288499999779, "cpu_total": 1.464969032000004, "depth": -1, "dgp": "O", "fixture_sha256": "10b126eb891885e7b6074374473c53703a9d4e0ec3203484095337159e5f69fd", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 225108, "wall_max": 0.8851515359999667, "wall_p50": 0.005665734499984865, "wall_p95": 0.00749620540007072, "wall_total": 1.4682977060001576}
{"child_peak_kib": 218756, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 96, "empty": 0, "exact_pag": 96, "exact_skeleton": 96, "false_positive": 4, "fn": 0, "fp": 4, "precision_one": 96, "recall_one": 100, "tp": 200}, "cpu_max": 0.08251557499999951, "cpu_p50": 0.012933838500000405, "cpu_p95": 0.02125119749999979, "cpu_total": 1.5840676619999976, "depth": -1, "dgp": "O", "fixture_sha256": "848b9f57c23a3ae14a022197bc124ea7a355020ba788d98ea40055b3bf752d04", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 226388, "wall_max": 0.08255726900006266, "wall_p50": 0.012943871500056048, "wall_p95": 0.021263377299817414, "wall_total": 1.5874932650003757}
{"child_peak_kib": 218756, "ci": "chisq", "counts": {"all_compelled_arrowheads": 93, "empty": 0, "exact_pag": 93, "exact_skeleton": 96, "false_positive": 4, "fn": 0, "fp": 4, "precision_one": 96, "recall_one": 100, "tp": 200}, "cpu_max": 0.010849779000000837, "cpu_p50": 0.006929960000000346, "cpu_p95": 0.009062765150001262, "cpu_total": 0.709326166999996, "depth": -1, "dgp": "O", "fixture_sha256": "4ec55dcd9f07d84f6335c3b158843b620e42328cfc56f1217cfb2f997956ff00", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 226900, "wall_max": 0.010856297999907838, "wall_p50": 0.006936186999951133, "wall_p95": 0.009070986050016928, "wall_total": 0.7102447749985004}
{"child_peak_kib": 218756, "ci": "chisq", "counts": {"all_compelled_arrowheads": 94, "empty": 0, "exact_pag": 94, "exact_skeleton": 94, "false_positive": 6, "fn": 0, "fp": 6, "precision_one": 94, "recall_one": 100, "tp": 200}, "cpu_max": 0.10004693299999978, "cpu_p50": 0.016804872999999887, "cpu_p95": 0.022073974749998896, "cpu_total": 1.946574659999996, "depth": -1, "dgp": "O", "fixture_sha256": "687738c6ec026640d56388a0aea827264912b3261632de63d0980f03e4927a2e", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 226900, "wall_max": 0.10008171200001925, "wall_p50": 0.016815010000073016, "wall_p95": 0.022102398749939304, "wall_total": 1.9477014410006177}
{"child_peak_kib": 218756, "ci": "gsq", "counts": {"all_compelled_arrowheads": 93, "empty": 0, "exact_pag": 93, "exact_skeleton": 96, "false_positive": 4, "fn": 0, "fp": 4, "precision_one": 96, "recall_one": 100, "tp": 200}, "cpu_max": 0.013694144000000463, "cpu_p50": 0.007003217499999437, "cpu_p95": 0.008710910850000173, "cpu_total": 0.7339020760000015, "depth": -1, "dgp": "O", "fixture_sha256": "4ec55dcd9f07d84f6335c3b158843b620e42328cfc56f1217cfb2f997956ff00", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 226900, "wall_max": 0.013709442000163108, "wall_p50": 0.007010663999949429, "wall_p95": 0.008723362900127539, "wall_total": 0.7348054580024836}
{"child_peak_kib": 218756, "ci": "gsq", "counts": {"all_compelled_arrowheads": 94, "empty": 0, "exact_pag": 94, "exact_skeleton": 94, "false_positive": 6, "fn": 0, "fp": 6, "precision_one": 94, "recall_one": 100, "tp": 200}, "cpu_max": 0.08564698100000001, "cpu_p50": 0.01711880849999936, "cpu_p95": 0.027432112949999508, "cpu_total": 1.978226632999986, "depth": -1, "dgp": "O", "fixture_sha256": "687738c6ec026640d56388a0aea827264912b3261632de63d0980f03e4927a2e", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 226900, "wall_max": 0.08565583299991886, "wall_p50": 0.0171319040000526, "wall_p95": 0.027465839099806988, "wall_total": 1.979418379000208}
{"child_peak_kib": 218756, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 95, "empty": 0, "exact_pag": 95, "exact_skeleton": 95, "false_positive": 5, "fn": 0, "fp": 5, "precision_one": 95, "recall_one": 100, "tp": 200}, "cpu_max": 0.01337758899999919, "cpu_p50": 0.006546306500000654, "cpu_p95": 0.009492338300000288, "cpu_total": 0.6879275509999978, "depth": -1, "dgp": "L", "fixture_sha256": "c6695ea76101de4f816386a174ec71c5e2c6c93e50f9f40d2727a8e99648e07c", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 226900, "wall_max": 0.01339206100010415, "wall_p50": 0.0065554095000379675, "wall_p95": 0.009504370550109794, "wall_total": 0.6888890709988118}
{"child_peak_kib": 218756, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 93, "empty": 0, "exact_pag": 93, "exact_skeleton": 93, "false_positive": 7, "fn": 0, "fp": 7, "precision_one": 93, "recall_one": 100, "tp": 200}, "cpu_max": 0.07999995700000007, "cpu_p50": 0.01266083600000023, "cpu_p95": 0.01514572715000053, "cpu_total": 1.4651119719999972, "depth": -1, "dgp": "L", "fixture_sha256": "b228586be0dcd6938a5e71c280d07a0382e5b1f8b5427b5653240965a058060a", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227028, "wall_max": 0.08000880400004462, "wall_p50": 0.012668168000004698, "wall_p95": 0.015153820150067075, "wall_total": 1.4661062469997432}
{"child_peak_kib": 218756, "ci": "chisq", "counts": {"all_compelled_arrowheads": 92, "empty": 0, "exact_pag": 92, "exact_skeleton": 93, "false_positive": 7, "fn": 0, "fp": 7, "precision_one": 93, "recall_one": 100, "tp": 200}, "cpu_max": 0.011257209000000046, "cpu_p50": 0.006806829000000292, "cpu_p95": 0.008288119399999693, "cpu_total": 0.7006091119999898, "depth": -1, "dgp": "L", "fixture_sha256": "0ec9622feb23cd4ea0997bbec519cd137c30dbae65a5e8459a284906d8f8c71e", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 227028, "wall_max": 0.011266628999919703, "wall_p50": 0.006813270000066041, "wall_p95": 0.008288691950031079, "wall_total": 0.701269043001048}
{"child_peak_kib": 218756, "ci": "chisq", "counts": {"all_compelled_arrowheads": 95, "empty": 0, "exact_pag": 95, "exact_skeleton": 95, "false_positive": 5, "fn": 0, "fp": 5, "precision_one": 95, "recall_one": 100, "tp": 200}, "cpu_max": 0.08675975499999922, "cpu_p50": 0.01679673949999927, "cpu_p95": 0.020847455399999323, "cpu_total": 1.849930274999993, "depth": -1, "dgp": "L", "fixture_sha256": "c569a35c2d0ff57371d163cfd62d35f6a535460884b0a446aa3bd80b6aedf073", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227028, "wall_max": 0.08677493699997285, "wall_p50": 0.016806086499968842, "wall_p95": 0.020859690350141586, "wall_total": 1.8510397729999113}
{"child_peak_kib": 218756, "ci": "gsq", "counts": {"all_compelled_arrowheads": 92, "empty": 0, "exact_pag": 92, "exact_skeleton": 93, "false_positive": 7, "fn": 0, "fp": 7, "precision_one": 93, "recall_one": 100, "tp": 200}, "cpu_max": 0.07452582099999994, "cpu_p50": 0.007760142499999567, "cpu_p95": 0.011317961999998967, "cpu_total": 0.8895121140000022, "depth": -1, "dgp": "L", "fixture_sha256": "0ec9622feb23cd4ea0997bbec519cd137c30dbae65a5e8459a284906d8f8c71e", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 227028, "wall_max": 0.07454027700009647, "wall_p50": 0.007770200500090141, "wall_p95": 0.011348021349806454, "wall_total": 0.890434563999861}
{"child_peak_kib": 218756, "ci": "gsq", "counts": {"all_compelled_arrowheads": 95, "empty": 0, "exact_pag": 95, "exact_skeleton": 95, "false_positive": 5, "fn": 0, "fp": 5, "precision_one": 95, "recall_one": 100, "tp": 200}, "cpu_max": 0.08531258799999719, "cpu_p50": 0.017851185499999644, "cpu_p95": 0.028319173800000458, "cpu_total": 2.02630798800001, "depth": -1, "dgp": "L", "fixture_sha256": "c569a35c2d0ff57371d163cfd62d35f6a535460884b0a446aa3bd80b6aedf073", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227028, "wall_max": 0.0853231969999797, "wall_p50": 0.017840159999991556, "wall_p95": 0.028345093649943462, "wall_total": 2.0274596550000297}
{"child_peak_kib": 218756, "ci": "fisherz", "counts": {"empty": 0, "exact_pag": 90, "exact_skeleton": 90, "false_positive": 10, "fn": 0, "fp": 10, "precision_one": 90, "recall_one": 100, "tp": 200}, "cpu_max": 0.012658461999997428, "cpu_p50": 0.006682978000000617, "cpu_p95": 0.009351693150000884, "cpu_total": 0.6989680570000019, "depth": -1, "dgp": "M", "fixture_sha256": "600ff32cc8ec25a7fa37f68f098f3bab8e2ffe95e2e5b9292b404c482d3875e2", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 227028, "wall_max": 0.012670557999854282, "wall_p50": 0.00668999449999319, "wall_p95": 0.009361977700098122, "wall_total": 0.6999151660002099}
{"child_peak_kib": 218756, "ci": "fisherz", "counts": {"empty": 0, "exact_pag": 96, "exact_skeleton": 96, "false_positive": 4, "fn": 0, "fp": 4, "precision_one": 96, "recall_one": 100, "tp": 200}, "cpu_max": 0.08672441399999897, "cpu_p50": 0.013712585000000388, "cpu_p95": 0.018433380050001877, "cpu_total": 1.6130376399999946, "depth": -1, "dgp": "M", "fixture_sha256": "a7d5ba39accabdc334318cddac20d600907274be26897bbe42950441fb296334", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227028, "wall_max": 0.08673399500003143, "wall_p50": 0.013720928499992624, "wall_p95": 0.018444283050098417, "wall_total": 1.6143323379999401}
{"child_peak_kib": 218756, "ci": "chisq", "counts": {"failure": 100, "failure_UNSUPPORTED_COMBINATION": 100, "false_positive": 100}, "cpu_max": 0.005678244999998583, "cpu_p50": 0.003018324499999281, "cpu_p95": 0.004298643350002251, "cpu_total": 0.3238261610000066, "depth": -1, "dgp": "M", "fixture_sha256": "74ab75168cb10409d1f3b5036fa8b7a986dac62acb672b7ab46d400c9a0099f8", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 227028, "wall_max": 0.005693602000064857, "wall_p50": 0.00302216500006125, "wall_p95": 0.004325343050095397, "wall_total": 0.3244745709998824}
{"child_peak_kib": 218756, "ci": "chisq", "counts": {"empty": 0, "exact_pag": 94, "exact_skeleton": 94, "false_positive": 6, "fn": 0, "fp": 6, "precision_one": 94, "recall_one": 100, "tp": 200}, "cpu_max": 0.09695343799999989, "cpu_p50": 0.018477201999999693, "cpu_p95": 0.0331686843500016, "cpu_total": 2.2361732559999865, "depth": -1, "dgp": "M", "fixture_sha256": "6f38e0d530868b2c65823194d586db84d5235238a05f3bbf2ade22b06017bb0e", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227028, "wall_max": 0.0969630929998857, "wall_p50": 0.018506584500073586, "wall_p95": 0.03318771959984588, "wall_total": 2.2375831990009374}
{"child_peak_kib": 218756, "ci": "gsq", "counts": {"failure": 100, "failure_UNSUPPORTED_COMBINATION": 100, "false_positive": 100}, "cpu_max": 0.008700214000000983, "cpu_p50": 0.003357847999998498, "cpu_p95": 0.006125892549999177, "cpu_total": 0.3852871039999748, "depth": -1, "dgp": "M", "fixture_sha256": "74ab75168cb10409d1f3b5036fa8b7a986dac62acb672b7ab46d400c9a0099f8", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 227028, "wall_max": 0.008717911000076128, "wall_p50": 0.0033678140000574786, "wall_p95": 0.006136191599978245, "wall_total": 0.3863257639973199}
{"child_peak_kib": 218756, "ci": "gsq", "counts": {"empty": 0, "exact_pag": 94, "exact_skeleton": 94, "false_positive": 6, "fn": 0, "fp": 6, "precision_one": 94, "recall_one": 100, "tp": 200}, "cpu_max": 0.0802052169999996, "cpu_p50": 0.017690676999999155, "cpu_p95": 0.029194242099998213, "cpu_total": 2.052880923999979, "depth": -1, "dgp": "M", "fixture_sha256": "6f38e0d530868b2c65823194d586db84d5235238a05f3bbf2ade22b06017bb0e", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 227028, "wall_max": 0.08021633699991071, "wall_p50": 0.017699304000075244, "wall_p95": 0.029213134249982887, "wall_total": 2.0540552089987614}
```

## cold worker 深さ−1、36試行

```text
Gaussian oracle O ['2', '2', '0', '-3/7', '3', '3']
Gaussian oracle L ['6', '6', '0', '-18/19', '3', '3']
Gaussian oracle M ['2', '2/21', '4', '0', '10', '2']
Discrete oracle O mass ['9/40', '1/8', '1/40', '1/8', '1/8', '1/40', '1/8', '9/40'] determinants {'(0, 1, None)': '1/10', '(0, 1, 0)': '1/40', '(0, 1, 1)': '1/40', '(0, 2, None)': '0', '(0, 2, 0)': '-1/100', '(0, 2, 1)': '-1/100', '(1, 2, None)': '1/10', '(1, 2, 0)': '1/40', '(1, 2, 1)': '1/40'}
Discrete oracle L mass ['43/200', '23/200', '7/200', '27/200', '27/200', '7/200', '23/200', '43/200'] determinants {'(0, 1, None)': '2/25', '(0, 1, 0)': '1/50', '(0, 1, 1)': '1/50', '(0, 2, None)': '0', '(0, 2, 0)': '-1/125', '(0, 2, 1)': '-1/125', '(1, 2, None)': '1/10', '(1, 2, 0)': '1/40', '(1, 2, 1)': '1/40'}
Discrete oracle M mass ['81/200', '9/200', '1/200', '9/200', '9/200', '1/200', '9/200', '81/200'] determinants {'(0, 1, None)': '1/5', '(0, 1, 0)': '9/500', '(0, 1, 1)': '9/500', '(0, 2, None)': '4/25', '(0, 2, 0)': '0', '(0, 2, 1)': '0', '(1, 2, None)': '1/5', '(1, 2, 0)': '9/500', '(1, 2, 1)': '9/500'}
ENV Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.43 3.12.16 numpy 2.2.6 cpu affinity 12 OPENBLAS 1 OMP 1 ABI FciRuntimeObservation(distribution_version='0.1.4.8', api_signature_hash='fb317b20b82d6490b5765b808de14b8847157b10698cd34683e47eba0b63f5d1', reason=None)
{"child_peak_kib": 220824, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 4, "empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 1.8414734040000011, "cpu_p50": 1.6970495589999999, "cpu_p95": 1.829981973750001, "cpu_total": 6.849166280000001, "depth": -1, "dgp": "O", "fixture_sha256": "17cf9c0aecc6d2c8d4cf4825bfad53fda071d359961086bb10348a0820062986", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 77076, "wall_max": 1.8426223480000772, "wall_p50": 1.697817013999952, "wall_p95": 1.8308889958000691, "wall_total": 6.85374509799999}
{"child_peak_kib": 220824, "ci": "chisq", "counts": {"all_compelled_arrowheads": 4, "empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 1.6344273410000003, "cpu_p50": 1.5869441279999998, "cpu_p95": 1.6274185733000004, "cpu_total": 6.391005267000001, "depth": -1, "dgp": "O", "fixture_sha256": "a9ca0ae9a77a7386e6ca853c671fb2bd61b7a953ca223f7025c45fccadd1a5e6", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 77076, "wall_max": 1.6341105100000277, "wall_p50": 1.5917095945001165, "wall_p95": 1.6278753560500376, "wall_total": 6.405343587000289}
{"child_peak_kib": 220824, "ci": "gsq", "counts": {"all_compelled_arrowheads": 4, "empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 1.810456570000003, "cpu_p50": 1.7111699289999995, "cpu_p95": 1.7988825620500024, "cpu_total": 6.886056722000001, "depth": -1, "dgp": "O", "fixture_sha256": "a9ca0ae9a77a7386e6ca853c671fb2bd61b7a953ca223f7025c45fccadd1a5e6", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 77076, "wall_max": 1.8140392180000617, "wall_p50": 1.7155760024999154, "wall_p95": 1.8022570342000335, "wall_total": 6.900817339999776}
{"child_peak_kib": 220824, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 4, "empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 1.6809480440000009, "cpu_p50": 1.6224179079999992, "cpu_p95": 1.6759125692000008, "cpu_total": 6.484700303999997, "depth": -1, "dgp": "L", "fixture_sha256": "92f47642ecda6fdc5f80de4087a6a3017cd954951ed327eab61abc91b145646a", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 77204, "wall_max": 1.6814432450000822, "wall_p50": 1.6240370575000043, "wall_p95": 1.6763120583500721, "wall_total": 6.490784328000018}
{"child_peak_kib": 220824, "ci": "chisq", "counts": {"all_compelled_arrowheads": 4, "empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 1.7351564899999943, "cpu_p50": 1.6317115609999977, "cpu_p95": 1.7221390840999946, "cpu_total": 6.586763540999993, "depth": -1, "dgp": "L", "fixture_sha256": "b53a905096bd3e83b216b3cadb83bee9112bf810e5e759e53c30871e4430dd8c", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 77204, "wall_max": 1.7348651980000795, "wall_p50": 1.6339992609998717, "wall_p95": 1.722497773150053, "wall_total": 6.595427168999777}
{"child_peak_kib": 220824, "ci": "gsq", "counts": {"all_compelled_arrowheads": 4, "empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 1.9709039520000076, "cpu_p50": 1.6585490259999993, "cpu_p95": 1.9262278116000064, "cpu_total": 6.818625822000008, "depth": -1, "dgp": "L", "fixture_sha256": "b53a905096bd3e83b216b3cadb83bee9112bf810e5e759e53c30871e4430dd8c", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 77204, "wall_max": 1.9715381739999884, "wall_p50": 1.6612624840000763, "wall_p95": 1.9272921569500112, "wall_total": 6.828227272000049}
{"child_peak_kib": 220824, "ci": "fisherz", "counts": {"empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 1.8027760689999894, "cpu_p50": 1.6496354435000065, "cpu_p95": 1.7850720972999918, "cpu_total": 6.678034636000007, "depth": -1, "dgp": "M", "fixture_sha256": "eac1e0c362dea65cc8a644246d9dac81133d38776f57fd06fe4663d222b665c3", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 77204, "wall_max": 1.8059152250000352, "wall_p50": 1.6508182805000615, "wall_p95": 1.7876441058500518, "wall_total": 6.687055105000127}
{"child_peak_kib": 220824, "ci": "chisq", "counts": {"empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 1.8400483619999974, "cpu_p50": 1.7442255554999981, "cpu_p95": 1.8287672239499972, "cpu_total": 7.0354165789999925, "depth": -1, "dgp": "M", "fixture_sha256": "97bbfe73da2aee646341e0ce33ed7704ad1cfb35951a355277a2336588bd8c45", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 77204, "wall_max": 1.8456787370000711, "wall_p50": 1.7452227935000337, "wall_p95": 1.8336582128000827, "wall_total": 7.043768225000122}
{"child_peak_kib": 220824, "ci": "gsq", "counts": {"empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 1.841962021999997, "cpu_p50": 1.7356386065000038, "cpu_p95": 1.8353810899999978, "cpu_total": 6.939301989999997, "depth": -1, "dgp": "M", "fixture_sha256": "97bbfe73da2aee646341e0ce33ed7704ad1cfb35951a355277a2336588bd8c45", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 77204, "wall_max": 1.843953104999855, "wall_p50": 1.7382313045000046, "wall_p95": 1.8373450682998738, "wall_total": 6.95131795899988}
```

## 全ノード独立の T2 対照

```text
Gaussian oracle O ['2', '2', '0', '-3/7', '3', '3']
Gaussian oracle L ['6', '6', '0', '-18/19', '3', '3']
Gaussian oracle M ['2', '2/21', '4', '0', '10', '2']
Discrete oracle O mass ['9/40', '1/8', '1/40', '1/8', '1/8', '1/40', '1/8', '9/40'] determinants {'(0, 1, None)': '1/10', '(0, 1, 0)': '1/40', '(0, 1, 1)': '1/40', '(0, 2, None)': '0', '(0, 2, 0)': '-1/100', '(0, 2, 1)': '-1/100', '(1, 2, None)': '1/10', '(1, 2, 0)': '1/40', '(1, 2, 1)': '1/40'}
Discrete oracle L mass ['43/200', '23/200', '7/200', '27/200', '27/200', '7/200', '23/200', '43/200'] determinants {'(0, 1, None)': '2/25', '(0, 1, 0)': '1/50', '(0, 1, 1)': '1/50', '(0, 2, None)': '0', '(0, 2, 0)': '-1/125', '(0, 2, 1)': '-1/125', '(1, 2, None)': '1/10', '(1, 2, 0)': '1/40', '(1, 2, 1)': '1/40'}
Discrete oracle M mass ['81/200', '9/200', '1/200', '9/200', '9/200', '1/200', '9/200', '81/200'] determinants {'(0, 1, None)': '1/5', '(0, 1, 0)': '9/500', '(0, 1, 1)': '9/500', '(0, 2, None)': '4/25', '(0, 2, 0)': '0', '(0, 2, 1)': '0', '(1, 2, None)': '1/5', '(1, 2, 0)': '9/500', '(1, 2, 1)': '9/500'}
ENV Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.43 3.12.16 numpy 2.2.6 cpu affinity 12 OPENBLAS 1 OMP 1 ABI FciRuntimeObservation(distribution_version='0.1.4.8', api_signature_hash='fb317b20b82d6490b5765b808de14b8847157b10698cd34683e47eba0b63f5d1', reason=None)
{"child_peak_kib": 218748, "ci": "fisherz", "counts": {"empty": 92, "exact_pag": 92, "exact_skeleton": 92, "false_positive": 8, "fn": 0, "fp": 8, "precision_one": 0, "recall_one": 100, "tp": 0}, "cpu_max": 0.9041940220000004, "cpu_p50": 0.012299392499999673, "cpu_p95": 0.02171196615000004, "cpu_total": 2.352395881000001, "depth": -1, "dgp": "N", "fixture_sha256": "2ec896ab0b4cb676f71834db28b8a5d611c74aae17aa88348a35baed4b9b7826", "n": 2048, "path": "null", "reps": 100, "self_peak_kib": 226432, "wall_max": 0.9039848639999946, "wall_p50": 0.012308791999885216, "wall_p95": 0.02175919490009619, "wall_total": 2.3534946540021338}
{"child_peak_kib": 218748, "ci": "chisq", "counts": {"empty": 91, "exact_pag": 91, "exact_skeleton": 91, "false_positive": 9, "fn": 0, "fp": 9, "precision_one": 0, "recall_one": 100, "tp": 0}, "cpu_max": 0.06914646900000054, "cpu_p50": 0.015982832999999808, "cpu_p95": 0.02272375610000008, "cpu_total": 1.7783017309999973, "depth": -1, "dgp": "N", "fixture_sha256": "88bf04b45aec54e7e959705e6d090f206cc882b9a6eb38d9a3ecaa114830c19f", "n": 2048, "path": "null", "reps": 100, "self_peak_kib": 226816, "wall_max": 0.06915558700029578, "wall_p50": 0.015993679500070357, "wall_p95": 0.02273542005002582, "wall_total": 1.7792267200011338}
{"child_peak_kib": 218748, "ci": "gsq", "counts": {"empty": 91, "exact_pag": 91, "exact_skeleton": 91, "false_positive": 9, "fn": 0, "fp": 9, "precision_one": 0, "recall_one": 100, "tp": 0}, "cpu_max": 0.07652036700000053, "cpu_p50": 0.016317996000000168, "cpu_p95": 0.024656758900000755, "cpu_total": 1.8739510009999991, "depth": -1, "dgp": "N", "fixture_sha256": "88bf04b45aec54e7e959705e6d090f206cc882b9a6eb38d9a3ecaa114830c19f", "n": 2048, "path": "null", "reps": 100, "self_peak_kib": 226816, "wall_max": 0.07652680099999998, "wall_p50": 0.01632574899986139, "wall_p95": 0.024330325949881618, "wall_total": 1.8746120539990443}
```

## 深さ0の探索対照

```text
Gaussian oracle O ['2', '2', '0', '-3/7', '3', '3']
Gaussian oracle L ['6', '6', '0', '-18/19', '3', '3']
Gaussian oracle M ['2', '2/21', '4', '0', '10', '2']
Discrete oracle O mass ['9/40', '1/8', '1/40', '1/8', '1/8', '1/40', '1/8', '9/40'] determinants {'(0, 1, None)': '1/10', '(0, 1, 0)': '1/40', '(0, 1, 1)': '1/40', '(0, 2, None)': '0', '(0, 2, 0)': '-1/100', '(0, 2, 1)': '-1/100', '(1, 2, None)': '1/10', '(1, 2, 0)': '1/40', '(1, 2, 1)': '1/40'}
Discrete oracle L mass ['43/200', '23/200', '7/200', '27/200', '27/200', '7/200', '23/200', '43/200'] determinants {'(0, 1, None)': '2/25', '(0, 1, 0)': '1/50', '(0, 1, 1)': '1/50', '(0, 2, None)': '0', '(0, 2, 0)': '-1/125', '(0, 2, 1)': '-1/125', '(1, 2, None)': '1/10', '(1, 2, 0)': '1/40', '(1, 2, 1)': '1/40'}
ENV Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.43 3.12.16 numpy 2.2.6 cpu affinity 12 OPENBLAS 1 OMP 1 ABI FciRuntimeObservation(distribution_version='0.1.4.8', api_signature_hash='fb317b20b82d6490b5765b808de14b8847157b10698cd34683e47eba0b63f5d1', reason=None)
{"child_peak_kib": 218708, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 94, "empty": 0, "exact_pag": 94, "exact_skeleton": 94, "false_positive": 6, "fn": 0, "fp": 6, "precision_one": 94, "recall_one": 100, "tp": 200}, "cpu_max": 1.0756824280000004, "cpu_p50": 0.005165496000000269, "cpu_p95": 0.006863759750000487, "cpu_total": 1.6008374700000014, "dgp": "O", "fixture_sha256": "10b126eb891885e7b6074374473c53703a9d4e0ec3203484095337159e5f69fd", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 224896, "wall_max": 1.076775027999929, "wall_p50": 0.005173286999934135, "wall_p95": 0.006952571000113039, "wall_total": 1.606004547998964}
{"child_peak_kib": 218708, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 96, "empty": 0, "exact_pag": 96, "exact_skeleton": 96, "false_positive": 4, "fn": 0, "fp": 4, "precision_one": 96, "recall_one": 100, "tp": 200}, "cpu_max": 0.07905187599999941, "cpu_p50": 0.010550036500000193, "cpu_p95": 0.013694067599999601, "cpu_total": 1.211191590000002, "dgp": "O", "fixture_sha256": "848b9f57c23a3ae14a022197bc124ea7a355020ba788d98ea40055b3bf752d04", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 226176, "wall_max": 0.07906097099998988, "wall_p50": 0.010560453499920186, "wall_p95": 0.013717466649939067, "wall_total": 1.21231816000045}
{"child_peak_kib": 218708, "ci": "chisq", "counts": {"all_compelled_arrowheads": 93, "empty": 0, "exact_pag": 93, "exact_skeleton": 93, "false_positive": 7, "fn": 0, "fp": 7, "precision_one": 93, "recall_one": 100, "tp": 200}, "cpu_max": 0.009030936000000267, "cpu_p50": 0.005985773500000402, "cpu_p95": 0.0076985947999996356, "cpu_total": 0.6203918690000014, "dgp": "O", "fixture_sha256": "4ec55dcd9f07d84f6335c3b158843b620e42328cfc56f1217cfb2f997956ff00", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 226560, "wall_max": 0.00904201399998783, "wall_p50": 0.005993832000172006, "wall_p95": 0.007713727400096104, "wall_total": 0.6213285890003135}
{"child_peak_kib": 218708, "ci": "chisq", "counts": {"all_compelled_arrowheads": 94, "empty": 0, "exact_pag": 94, "exact_skeleton": 94, "false_positive": 6, "fn": 0, "fp": 6, "precision_one": 94, "recall_one": 100, "tp": 200}, "cpu_max": 0.08270550299999968, "cpu_p50": 0.015422675499999983, "cpu_p95": 0.02065618484999952, "cpu_total": 1.7047268159999955, "dgp": "O", "fixture_sha256": "687738c6ec026640d56388a0aea827264912b3261632de63d0980f03e4927a2e", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 226560, "wall_max": 0.08272555299981832, "wall_p50": 0.015431578999937301, "wall_p95": 0.020675980800103827, "wall_total": 1.7065771089983173}
{"child_peak_kib": 218708, "ci": "gsq", "counts": {"all_compelled_arrowheads": 93, "empty": 0, "exact_pag": 93, "exact_skeleton": 93, "false_positive": 7, "fn": 0, "fp": 7, "precision_one": 93, "recall_one": 100, "tp": 200}, "cpu_max": 0.009781395999999276, "cpu_p50": 0.006138046499999827, "cpu_p95": 0.008065533100000221, "cpu_total": 0.6410183459999876, "dgp": "O", "fixture_sha256": "4ec55dcd9f07d84f6335c3b158843b620e42328cfc56f1217cfb2f997956ff00", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 226560, "wall_max": 0.009789403000013408, "wall_p50": 0.006154819000130374, "wall_p95": 0.00807948045004423, "wall_total": 0.641858729001342}
{"child_peak_kib": 218708, "ci": "gsq", "counts": {"all_compelled_arrowheads": 94, "empty": 0, "exact_pag": 94, "exact_skeleton": 94, "false_positive": 6, "fn": 0, "fp": 6, "precision_one": 94, "recall_one": 100, "tp": 200}, "cpu_max": 0.07966450399999836, "cpu_p50": 0.01556021099999949, "cpu_p95": 0.018591034550000884, "cpu_total": 1.7027499609999897, "dgp": "O", "fixture_sha256": "687738c6ec026640d56388a0aea827264912b3261632de63d0980f03e4927a2e", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 226560, "wall_max": 0.07967316199983543, "wall_p50": 0.01556939449994843, "wall_p95": 0.018601280300151755, "wall_total": 1.703921197999989}
{"child_peak_kib": 218708, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 95, "empty": 0, "exact_pag": 95, "exact_skeleton": 95, "false_positive": 5, "fn": 0, "fp": 5, "precision_one": 95, "recall_one": 100, "tp": 200}, "cpu_max": 0.07114105899999856, "cpu_p50": 0.005680989000000025, "cpu_p95": 0.007771087399999565, "cpu_total": 0.6562687650000036, "dgp": "L", "fixture_sha256": "c6695ea76101de4f816386a174ec71c5e2c6c93e50f9f40d2727a8e99648e07c", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 226560, "wall_max": 0.07115153299992016, "wall_p50": 0.005691604500043468, "wall_p95": 0.0077829660000702456, "wall_total": 0.6571998389993041}
{"child_peak_kib": 218708, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 93, "empty": 0, "exact_pag": 93, "exact_skeleton": 93, "false_positive": 7, "fn": 0, "fp": 7, "precision_one": 93, "recall_one": 100, "tp": 200}, "cpu_max": 0.09205786499999746, "cpu_p50": 0.011091127000002032, "cpu_p95": 0.01347480500000042, "cpu_total": 1.283125020999993, "dgp": "L", "fixture_sha256": "b228586be0dcd6938a5e71c280d07a0382e5b1f8b5427b5653240965a058060a", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 226688, "wall_max": 0.09207031500000085, "wall_p50": 0.011104683500093415, "wall_p95": 0.013484322299996162, "wall_total": 1.2843283730007897}
{"child_peak_kib": 218708, "ci": "chisq", "counts": {"all_compelled_arrowheads": 92, "empty": 0, "exact_pag": 92, "exact_skeleton": 92, "false_positive": 8, "fn": 0, "fp": 8, "precision_one": 92, "recall_one": 100, "tp": 200}, "cpu_max": 0.009102397000003037, "cpu_p50": 0.006671739499997997, "cpu_p95": 0.008738957749999443, "cpu_total": 0.6914540349999818, "dgp": "L", "fixture_sha256": "0ec9622feb23cd4ea0997bbec519cd137c30dbae65a5e8459a284906d8f8c71e", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 226688, "wall_max": 0.009112453999932768, "wall_p50": 0.006680633999962993, "wall_p95": 0.008750531750172286, "wall_total": 0.6925679720004609}
{"child_peak_kib": 218708, "ci": "chisq", "counts": {"all_compelled_arrowheads": 95, "empty": 0, "exact_pag": 95, "exact_skeleton": 95, "false_positive": 5, "fn": 0, "fp": 5, "precision_one": 95, "recall_one": 100, "tp": 200}, "cpu_max": 0.08566896499999999, "cpu_p50": 0.016341525999999718, "cpu_p95": 0.01985158230000117, "cpu_total": 1.7922386800000005, "dgp": "L", "fixture_sha256": "c569a35c2d0ff57371d163cfd62d35f6a535460884b0a446aa3bd80b6aedf073", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 226688, "wall_max": 0.08568031200002224, "wall_p50": 0.016350868499898752, "wall_p95": 0.019861077049984032, "wall_total": 1.793540616999735}
{"child_peak_kib": 218708, "ci": "gsq", "counts": {"all_compelled_arrowheads": 92, "empty": 0, "exact_pag": 92, "exact_skeleton": 92, "false_positive": 8, "fn": 0, "fp": 8, "precision_one": 92, "recall_one": 100, "tp": 200}, "cpu_max": 0.01036373099999821, "cpu_p50": 0.006676071500001157, "cpu_p95": 0.008619113550000713, "cpu_total": 0.6854855679999794, "dgp": "L", "fixture_sha256": "0ec9622feb23cd4ea0997bbec519cd137c30dbae65a5e8459a284906d8f8c71e", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 226688, "wall_max": 0.010417492999977185, "wall_p50": 0.006684073000087665, "wall_p95": 0.00862898125008087, "wall_total": 0.686397277001106}
{"child_peak_kib": 218708, "ci": "gsq", "counts": {"all_compelled_arrowheads": 95, "empty": 0, "exact_pag": 95, "exact_skeleton": 95, "false_positive": 5, "fn": 0, "fp": 5, "precision_one": 95, "recall_one": 100, "tp": 200}, "cpu_max": 0.08789292999999887, "cpu_p50": 0.016151127000000542, "cpu_p95": 0.02004845340000063, "cpu_total": 1.8103926129999977, "dgp": "L", "fixture_sha256": "c569a35c2d0ff57371d163cfd62d35f6a535460884b0a446aa3bd80b6aedf073", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 226688, "wall_max": 0.08790483500001756, "wall_p50": 0.016189835500085792, "wall_p95": 0.02006070690005117, "wall_total": 1.811597545000268}
{"child_peak_kib": 218708, "ci": "fisherz", "counts": {"empty": 0, "exact_pag": 0, "exact_skeleton": 0, "false_positive": 100, "fn": 0, "fp": 100, "precision_one": 0, "recall_one": 100, "tp": 200}, "cpu_max": 0.009748896000001395, "cpu_p50": 0.005892580500001188, "cpu_p95": 0.008781452299999513, "cpu_total": 0.6262428989999975, "dgp": "M", "fixture_sha256": "600ff32cc8ec25a7fa37f68f098f3bab8e2ffe95e2e5b9292b404c482d3875e2", "n": 512, "path": "warm", "reps": 100, "self_peak_kib": 226688, "wall_max": 0.009767805999899792, "wall_p50": 0.005903567500013196, "wall_p95": 0.008801133450003816, "wall_total": 0.6273485949993756}
{"child_peak_kib": 218708, "ci": "fisherz", "counts": {"empty": 0, "exact_pag": 0, "exact_skeleton": 0, "false_positive": 100, "fn": 0, "fp": 100, "precision_one": 0, "recall_one": 100, "tp": 200}, "cpu_max": 0.08190660100000002, "cpu_p50": 0.011248182500001036, "cpu_p95": 0.013252924550001665, "cpu_total": 1.2821180490000224, "dgp": "M", "fixture_sha256": "a7d5ba39accabdc334318cddac20d600907274be26897bbe42950441fb296334", "n": 2048, "path": "warm", "reps": 100, "self_peak_kib": 226816, "wall_max": 0.08191588099998626, "wall_p50": 0.011257885500072007, "wall_p95": 0.01326484289994596, "wall_total": 1.2835981630018978}
```

## 深さ0の cold 対照

```text
Gaussian oracle O ['2', '2', '0', '-3/7', '3', '3']
Gaussian oracle L ['6', '6', '0', '-18/19', '3', '3']
Gaussian oracle M ['2', '2/21', '4', '0', '10', '2']
Discrete oracle O mass ['9/40', '1/8', '1/40', '1/8', '1/8', '1/40', '1/8', '9/40'] determinants {'(0, 1, None)': '1/10', '(0, 1, 0)': '1/40', '(0, 1, 1)': '1/40', '(0, 2, None)': '0', '(0, 2, 0)': '-1/100', '(0, 2, 1)': '-1/100', '(1, 2, None)': '1/10', '(1, 2, 0)': '1/40', '(1, 2, 1)': '1/40'}
Discrete oracle L mass ['43/200', '23/200', '7/200', '27/200', '27/200', '7/200', '23/200', '43/200'] determinants {'(0, 1, None)': '2/25', '(0, 1, 0)': '1/50', '(0, 1, 1)': '1/50', '(0, 2, None)': '0', '(0, 2, 0)': '-1/125', '(0, 2, 1)': '-1/125', '(1, 2, None)': '1/10', '(1, 2, 0)': '1/40', '(1, 2, 1)': '1/40'}
ENV Linux-6.18.58.1-microsoft-standard-WSL2-x86_64-with-glibc2.43 3.12.16 numpy 2.2.6 cpu affinity 12 OPENBLAS 1 OMP 1 ABI FciRuntimeObservation(distribution_version='0.1.4.8', api_signature_hash='fb317b20b82d6490b5765b808de14b8847157b10698cd34683e47eba0b63f5d1', reason=None)
{"child_peak_kib": 220128, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 4, "empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 1.7755502529999996, "cpu_p50": 1.7128504949999996, "cpu_p95": 1.7712481125999997, "cpu_total": 6.868186330999999, "dgp": "O", "fixture_sha256": "17cf9c0aecc6d2c8d4cf4825bfad53fda071d359961086bb10348a0820062986", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 76704, "wall_max": 1.7778243049999674, "wall_p50": 1.7139379005000137, "wall_p95": 1.7734570080499794, "wall_total": 6.873497375999932}
{"child_peak_kib": 220128, "ci": "chisq", "counts": {"all_compelled_arrowheads": 4, "empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 1.864341605, "cpu_p50": 1.7334831374999995, "cpu_p95": 1.8565219935499997, "cpu_total": 6.967349355000001, "dgp": "O", "fixture_sha256": "a9ca0ae9a77a7386e6ca853c671fb2bd61b7a953ca223f7025c45fccadd1a5e6", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 76704, "wall_max": 1.864384211000015, "wall_p50": 1.7406753205000314, "wall_p95": 1.8571272375500143, "wall_total": 6.984204165000165}
{"child_peak_kib": 220128, "ci": "gsq", "counts": {"all_compelled_arrowheads": 4, "empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 2.391579372999999, "cpu_p50": 1.9467124560000002, "cpu_p95": 2.3458267368999994, "cpu_total": 7.948994504999998, "dgp": "O", "fixture_sha256": "a9ca0ae9a77a7386e6ca853c671fb2bd61b7a953ca223f7025c45fccadd1a5e6", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 76704, "wall_max": 2.3941285690000313, "wall_p50": 1.9478350524999541, "wall_p95": 2.348355716650019, "wall_total": 7.9585641529999975}
{"child_peak_kib": 220128, "ci": "fisherz", "counts": {"all_compelled_arrowheads": 4, "empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 2.0343922899999995, "cpu_p50": 1.9142864605000014, "cpu_p95": 2.0176987442499996, "cpu_total": 7.652898351000005, "dgp": "L", "fixture_sha256": "92f47642ecda6fdc5f80de4087a6a3017cd954951ed327eab61abc91b145646a", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 76704, "wall_max": 2.037536087000035, "wall_p50": 1.917903774499905, "wall_p95": 2.020826049350023, "wall_total": 7.666228335999904}
{"child_peak_kib": 220128, "ci": "chisq", "counts": {"all_compelled_arrowheads": 4, "empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 1.8390150289999951, "cpu_p50": 1.7156221909999996, "cpu_p95": 1.8237507069499952, "cpu_total": 6.924391975999992, "dgp": "L", "fixture_sha256": "b53a905096bd3e83b216b3cadb83bee9112bf810e5e759e53c30871e4430dd8c", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 76704, "wall_max": 1.841593716000034, "wall_p50": 1.7164403599999787, "wall_p95": 1.826113255350026, "wall_total": 6.932697603999941}
{"child_peak_kib": 220128, "ci": "gsq", "counts": {"all_compelled_arrowheads": 4, "empty": 0, "exact_pag": 4, "exact_skeleton": 4, "false_positive": 0, "fn": 0, "fp": 0, "precision_one": 4, "recall_one": 4, "tp": 8}, "cpu_max": 1.884316897000005, "cpu_p50": 1.8595364450000034, "cpu_p95": 1.8814065401500053, "cpu_total": 7.387785170000008, "dgp": "L", "fixture_sha256": "b53a905096bd3e83b216b3cadb83bee9112bf810e5e759e53c30871e4430dd8c", "n": 2048, "path": "cold", "reps": 4, "self_peak_kib": 76704, "wall_max": 1.8896226980000392, "wall_p50": 1.8602152049999177, "wall_p95": 1.8859768835000181, "wall_total": 7.397009177999735}
```

## 母集団 CI と JCS 反例

```text
full latent DAG faithfulness Gaussian+binary 24 pair/conditioning cases per DGP
{"case": "common JCS context sensitivity", "value": {"alpha": 0.123456789}, "default": ["{\"alpha\":0.123456789}", "55968803059efe675dcd30f924acdb2ab19a2cb9e6061cd18ed4feea0c2e9231"], "decimal_precision_6": ["{\"alpha\":0.123457}", "8767723d9bf928dac36e5e25119c72f134a874a869a89b973818b7169d1a33b0"]}
{"case": "common JCS context sensitivity", "value": {"coefficient": 0.123456789}, "default": ["{\"coefficient\":0.123456789}", "649e09e9976d86501a103fa48418ef5a26fc80d10056a78f86922b4b748beb46"], "decimal_precision_6": ["{\"coefficient\":0.123457}", "f9cbf7328fe3c1838a7ef59ce5c346bf7e2d15a471be476275c553c5743e6f80"]}
```

## R・計数・設計通過確率

```text
{"K": 18, "fpr_design": 0.06, "z": 2.7729212946086617, "min_mcse": 3600, "minimum": 3600, "chosen": 3600, "family_pass_lb": 0.9999999988213055, "cutoffs": {"P": 2947, "R": 2947, "FPR": 310}, "per_comparison_power": {"P": 1.0, "R": 1.0, "FPR": 0.9999999998035509}, "mcse": {"P": 0.004999999999999999, "R": 0.003632415786283896, "FPR": 0.003958114029012639}}
{"K": 18, "fpr_design": 0.07, "z": 2.7729212946086617, "min_mcse": 3600, "minimum": 3600, "chosen": 3600, "family_pass_lb": 0.9993673007985062, "cutoffs": {"P": 2947, "R": 2947, "FPR": 310}, "per_comparison_power": {"P": 1.0, "R": 1.0, "FPR": 0.9998945501330844}, "mcse": {"P": 0.004999999999999999, "R": 0.003632415786283896, "FPR": 0.004252450274057691}}
{"K": 18, "fpr_design": 0.08, "z": 2.7729212946086617, "min_mcse": 3600, "minimum": 4977, "chosen": 5000, "family_pass_lb": 0.9023942995700827, "cutoffs": {"P": 4079, "R": 4079, "FPR": 441}, "per_comparison_power": {"P": 1.0, "R": 1.0, "FPR": 0.9837323832616804}, "mcse": {"P": 0.004242640687119285, "R": 0.0030822070014844896, "FPR": 0.0038366652186501756}}
{"K": 18, "fpr_design": 0.09, "z": 2.7729212946086617, "min_mcse": 3600, "minimum": 20769, "chosen": 20800, "family_pass_lb": 0.9011222551391564, "cutoffs": {"P": 16800, "R": 16800, "FPR": 1960}, "per_comparison_power": {"P": 1.0, "R": 1.0, "FPR": 0.9835203758565261}, "mcse": {"P": 0.002080125735844609, "R": 0.001511176312067473, "FPR": 0.001984313483298443}}
{"K": 27, "fpr_design": 0.06, "z": 2.902353478942132, "min_mcse": 3600, "minimum": 3600, "chosen": 3600, "family_pass_lb": 0.9999999941966762, "cutoffs": {"P": 2950, "R": 2950, "FPR": 307}, "per_comparison_power": {"P": 1.0, "R": 1.0, "FPR": 0.9999999993551862}, "mcse": {"P": 0.004999999999999999, "R": 0.003632415786283896, "FPR": 0.003958114029012639}}
{"K": 27, "fpr_design": 0.07, "z": 2.902353478942132, "min_mcse": 3600, "minimum": 3600, "chosen": 3600, "family_pass_lb": 0.9980697940438762, "cutoffs": {"P": 2950, "R": 2950, "FPR": 307}, "per_comparison_power": {"P": 1.0, "R": 1.0, "FPR": 0.9997855326715418}, "mcse": {"P": 0.004999999999999999, "R": 0.003632415786283896, "FPR": 0.004252450274057691}}
{"K": 27, "fpr_design": 0.08, "z": 2.902353478942132, "min_mcse": 3600, "minimum": 5570, "chosen": 5600, "family_pass_lb": 0.8935144677575737, "cutoffs": {"P": 4567, "R": 4567, "FPR": 494}, "per_comparison_power": {"P": 1.0, "R": 1.0, "FPR": 0.988168274195286}, "mcse": {"P": 0.004008918628686365, "R": 0.0029124118625535886, "FPR": 0.003625307868699863}}
{"K": 27, "fpr_design": 0.09, "z": 2.902353478942132, "min_mcse": 3600, "minimum": 23289, "chosen": 23300, "family_pass_lb": 0.9002497719929607, "cutoffs": {"P": 18818, "R": 18818, "FPR": 2197}, "per_comparison_power": {"P": 1.0, "R": 1.0, "FPR": 0.9889166413325512}, "mcse": {"P": 0.001965365346241255, "R": 0.0014278048219004101, "FPR": 0.001874839048885922}}
18 4977 cutoffs {'P': 4060, 'R': 4060, 'FPR': 439} family_lb 0.901582 min_power 0.983597
18 5000 cutoffs {'P': 4079, 'R': 4079, 'FPR': 441} family_lb 0.902394 min_power 0.983732
18 5600 cutoffs {'P': 4564, 'R': 4564, 'FPR': 497} family_lb 0.951589 min_power 0.991931
18 5800 cutoffs {'P': 4725, 'R': 4725, 'FPR': 516} family_lb 0.963356 min_power 0.993893
18 6000 cutoffs {'P': 4886, 'R': 4886, 'FPR': 535} family_lb 0.972298 min_power 0.995383
18 10000 cutoffs {'P': 8111, 'R': 8111, 'FPR': 916} family_lb 0.999923 min_power 0.999987
27 5570 cutoffs {'P': 4543, 'R': 4543, 'FPR': 492} family_lb 0.900281 min_power 0.98892
27 5000 cutoffs {'P': 4083, 'R': 4083, 'FPR': 438} family_lb 0.788286 min_power 0.976476
27 5600 cutoffs {'P': 4567, 'R': 4567, 'FPR': 494} family_lb 0.893514 min_power 0.988168
27 5800 cutoffs {'P': 4729, 'R': 4729, 'FPR': 513} family_lb 0.918916 min_power 0.990991
27 6000 cutoffs {'P': 4890, 'R': 4890, 'FPR': 532} family_lb 0.938358 min_power 0.993151
27 10000 cutoffs {'P': 8117, 'R': 8117, 'FPR': 912} family_lb 0.999787 min_power 0.999976
33 5723 cutoffs {'P': 4669, 'R': 4669, 'FPR': 505, 'endpoint': 4669} family_lb 0.901858 min_power 0.989095
33 5000 cutoffs {'P': 4084, 'R': 4084, 'FPR': 437, 'endpoint': 4084} family_lb 0.761636 min_power 0.973515
33 5600 cutoffs {'P': 4569, 'R': 4569, 'FPR': 493, 'endpoint': 4569} family_lb 0.8795 min_power 0.986611
33 5800 cutoffs {'P': 4731, 'R': 4731, 'FPR': 512, 'endpoint': 4731} family_lb 0.90805 min_power 0.989783
33 6000 cutoffs {'P': 4892, 'R': 4892, 'FPR': 531, 'endpoint': 4892} family_lb 0.929958 min_power 0.992218
33 10000 cutoffs {'P': 8119, 'R': 8119, 'FPR': 911, 'endpoint': 8119} family_lb 0.999752 min_power 0.999972
```

## 対象 pytest

```text
........                                                                 [100%]
8 passed in 7.49s
```

## 再現コード e11-g01-s09-pilot.py

```python
import contextlib
from fractions import Fraction as F
from dataclasses import replace
import hashlib
import importlib.util
import io
import itertools as it
import json
import os
import platform
import resource
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
from ariadne.scientific.causal_methods import _fci_worker

sha="72bcd6acaab6caf48827bf2bb6cd5e249afd658b"
def git(*args):
    return subprocess.check_output(["git",*args],text=True).strip()
assert git("rev-parse",f"{sha}:src")==git("rev-parse","HEAD:src")
assert git("rev-parse",f"{sha}:tests")==git("rev-parse","HEAD:tests")
assert not git("status","--porcelain")
assert sys.version_info[:2]==(3,12)

spec=importlib.util.spec_from_file_location("f",Path("tests/enhancement/enh_e11/g01/integration/test_fci_discovery.py"))
fx=importlib.util.module_from_spec(spec)
spec.loader.exec_module(fx)
probe=fx.FciBackend().probe()
assert probe.reason is None
root=2026112501
depth=int(os.environ.get("E11_DEPTH","0"))
names=fx.NAMES
x,m,z=names
pairs=list(it.combinations(range(3),2))
def key_marks(a,ma,b,mb):
    return (a,b,ma,mb) if a<b else (b,a,mb,ma)
oracle={"N":set(),
    "O":{key_marks(x,"CIRCLE",m,"ARROW"),key_marks(z,"CIRCLE",m,"ARROW")},
    "L":{key_marks(x,"CIRCLE",m,"ARROW"),key_marks(z,"CIRCLE",m,"ARROW")},
    "M":{key_marks(x,"CIRCLE",m,"CIRCLE"),key_marks(z,"CIRCLE",m,"CIRCLE")},
}
cov={"O":np.array([[1,2,0],[2,14,3],[0,3,1]]),
     "L":np.array([[5,6,0],[6,19,3],[0,3,1]]),
     "M":np.array([[1,2,4],[2,5,10],[4,10,21]])}
for d,c in cov.items():
    pattern=[]
    assert np.linalg.eigvalsh(c)[0]>0
    for a,b in pairs:
        k=3-a-b
        pattern.extend([F(int(c[a,b])),F(int(c[a,b]))-F(int(c[a,k]*c[b,k]),int(c[k,k]))])
    assert [idx for idx,r in enumerate(pattern) if r==0]==([3] if d=="M" else [2])
    print("Gaussian oracle",d,list(map(str,pattern)),flush=True)

def prob(value,p):
    return p if value else 1-p
for d in ("O","L","M"):
    mass={}
    for a,b,c in it.product((0,1),repeat=3):
        if d=="O":
            mass[a,b,c]=F(1,4)*prob(b,F(1+4*a+4*c,10))
        elif d=="M":
            mass[a,b,c]=F(1,2)*prob(b,F(1+8*a,10))*prob(c,F(1+8*b,10))
        else:
            mass[a,b,c]=F(1,4)*sum(prob(a,F(1+8*h,10))*prob(b,F(1+4*h+4*c,10)) for h in (0,1))
    assert sum(mass.values())==1 and min(mass.values())>0
    determinants={}
    for i,j in pairs:
        k=3-i-j
        for value in (None,0,1):
            cells={(u,v):sum(p for row,p in mass.items() if (row[i],row[j])==(u,v)
                             and (value is None or row[k]==value)) for u,v in it.product((0,1),repeat=2)}
            determinants[str((i,j,value))]=cells[0,0]*cells[1,1]-cells[0,1]*cells[1,0]
    assert [key for key,det in determinants.items() if det==0]==(["(0, 2, 0)","(0, 2, 1)"] if d=="M" else ["(0, 2, None)"])
    print("Discrete oracle",d,"mass",list(map(str,mass.values())),"determinants",{k:str(v) for k,v in determinants.items()},flush=True)

def seed_words(campaign,d,kind,n,rep,role):
    key=f"G01-T2-v1|{root}|{campaign}|{d}|{kind}|{n}|{rep}|{role}".encode()
    return np.frombuffer(hashlib.sha256(key).digest(),dtype="<u4").tolist()

def data(campaign,d,kind,n,rep):
    rng=np.random.Generator(np.random.PCG64DXSM(np.random.SeedSequence(seed_words(campaign,d,kind,n,rep,"data"))))
    if kind=="G":
        u,v,e,l=rng.normal(size=(4,n))
        if d=="N": cols=(u,v,e)
        if d=="O": cols=(u,2*u+3*v+e,v)
        if d=="L": cols=(2*u+e,3*u+3*v+l,v)
        if d=="M": cols=(u,2*u+v,2*(2*u+v)+e)
    else:
        a,b,c,e=rng.random(size=(4,n))
        z=(b<.5).astype(int)
        if d=="N":
            cols=((a<.5).astype(int),(c<.5).astype(int),z)
        elif d=="O":
            x=(a<.5).astype(int)
            cols=(x,(c<.1+.4*x+.4*z).astype(int),z)
        elif d=="M":
            x=(a<.5).astype(int)
            m=(c<.1+.8*x).astype(int)
            cols=(x,m,(e<.1+.8*m).astype(int))
        else:
            h=(a<.5).astype(int)
            cols=((c<.1+.8*h).astype(int),(e<.1+.4*h+.4*z).astype(int),z)
    return np.array(cols).T.tolist()

class InProcessWorker:
    def fit(self,request,values):
        profile=request.study.to_payload()["method"]["config"]["indep_test"]
        wire={"action":"fit","config":request.study.to_payload()["method"]["config"],
              "rows":values.tolist(),"columns":list(request.columns),"version":probe.distribution_version,
              "api_signature_hash":probe.api_signature_hash,"seed":None}
        with contextlib.redirect_stdout(io.StringIO()):
            return _fci_worker._run(wire)

def cpu():
    return time.process_time()+sum(getattr(resource.getrusage(resource.RUSAGE_CHILDREN),f"ru_{t}time") for t in ("u","s"))

def run_cell(d,ci,n,reps,mode):
    backend=fx.FciBackend if mode=="cold" else InProcessWorker
    registry=fx._registry(probe,backend)
    dispatcher=fx.LocalDiscoveryDispatcher(registry)
    counts=Counter()
    cs=[]
    ws=[]
    dataset_hash=hashlib.sha256()
    for rep in range(reps):
        start_cpu,start_wall=cpu(),time.perf_counter()
        rows=data(mode,d,"G" if ci=="fisherz" else "D",n,rep)
        dataset_hash.update(np.asarray(rows,dtype="<f8" if ci=="fisherz" else "<i8").tobytes())
        sink=fx.Sink()
        ref=oracle[d]
        ref_edges={edge[:2] for edge in ref}
        try:
            req=fx._request(ci,rows,registry,domains=None if ci=="fisherz" else ((0,1),)*3)
            if depth!=0:
                study=req.study.to_payload()
                study["method"]["config"].update(depth=depth,max_path_length=depth)
                decoded=fx.StrictLocalConfigDecoder().decode(fx.jcs.canonical_bytes(study),declared_format="json")
                req=replace(req,capability_request=replace(req.capability_request,study=decoded),decode_dataset=fx.decode_fixture_dataset)
            result=dispatcher.discover(req,sink=sink)
            assert result.graph.nodes==names and set(sink.writes)=={"graph.json"}
            obs={key_marks(e.source,e.source_mark,e.target,e.target_mark) for e in result.graph.edges}
            predicted={edge[:2] for edge in obs}
            tp=len(ref_edges&predicted)
            counts.update(precision_one=bool(predicted) and predicted<=ref_edges,recall_one=ref_edges<=predicted,
                          false_positive=bool(predicted-ref_edges),exact_pag=obs==ref,exact_skeleton=predicted==ref_edges,
                          tp=tp,fp=len(predicted-ref_edges),fn=len(ref_edges-predicted),empty=not predicted)
            if d in ("O","L"):
                arrow_points={(a if l=="ARROW" else b, (a,b)) for a,b,l,r in ref}
                got={(a,(a,b)) for a,b,l,r in obs if l=="ARROW"}|{(b,(a,b)) for a,b,l,r in obs if r=="ARROW"}
                counts["all_compelled_arrowheads"]+=arrow_points<=got
        except fx.ContractViolation as e:
            counts["failure"]+=1
            counts["failure_"+e.reason.code]+=1
            counts["false_positive"]+=1
        cs.append(cpu()-start_cpu)
        ws.append(time.perf_counter()-start_wall)
    return dict(dgp=d,ci=ci,n=n,reps=reps,path=mode,depth=depth,counts=dict(counts),fixture_sha256=dataset_hash.hexdigest(),
                cpu_total=sum(cs),wall_total=sum(ws),cpu_p50=float(np.median(cs)),cpu_p95=float(np.quantile(cs,.95)),
                cpu_max=max(cs),wall_p50=float(np.median(ws)),wall_p95=float(np.quantile(ws,.95)),wall_max=max(ws),
                self_peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                child_peak_kib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)

print("ENV",platform.platform(),sys.version.split()[0],"numpy",np.__version__,"cpu affinity",len(os.sched_getaffinity(0)),
      "OPENBLAS",os.environ.get("OPENBLAS_NUM_THREADS"),"OMP",os.environ.get("OMP_NUM_THREADS"),"ABI",probe,flush=True)
mode=sys.argv[1]
runs=[(d,ci,n,100) for d in ("O","L") for ci in ("fisherz","chisq","gsq") for n in (512,2048)]
runs += [("M",ci,n,100) for ci in (("fisherz",) if depth==0 else ("fisherz","chisq","gsq")) for n in (512,2048)]
if mode=="cold":
    runs=[(d,ci,2048,4) for d in (("O","L") if depth==0 else ("O","L","M")) for ci in ("fisherz","chisq","gsq")]
if mode=="null":
    runs=[("N",ci,2048,100) for ci in ("fisherz","chisq","gsq")]
for args in runs:
    print(json.dumps(run_cell(*args,mode),sort_keys=True),flush=True)
```

## 再現コード e11-g01-s09-inventory.py

```python
from collections import Counter
import hashlib,json,re,subprocess,sys
from pathlib import Path
w=Path(sys.argv[1])
rd=w/"00_enhance_background/Revised_requirements_definition_documents"
review=rd/"combined_review"
inventory=json.loads((review/"s09_g01_scoped_review_inventory_draft8.json").read_text())
target="211f8b75245b849c2a4b2c057d656ef191df4d28"
candidate="72bcd6acaab6caf48827bf2bb6cd5e249afd658b"
baseline="307404e01c43bb83a286986f8f6d124e53032509"
def git(*args):
    return subprocess.check_output(["git",*args],text=True).strip()
def tree(sha):
    return {name: object for line in git("ls-tree","-r",sha).splitlines()
            for info,name in [line.split("\t",1)] for mode,kind,object in [info.split()]}
old,revised,current,source,implementation=map(tree,(inventory["global_normative_source_full_sha"],target,"HEAD",candidate,baseline))
rows=[]
stats=Counter()
for row in inventory["entries"]:
    relative=row["path"]
    path=(w/relative).as_posix()
    stats[row["scope_class"]]+=1
    previous=row["blob_sha"]
    actual=revised.get(path)
    if old.get(path)!=previous:
        stats["historical_index_mismatch"]+=1
    relation="changed" if actual!=previous else "same"
    stats[f'{row["scope_class"]}/{relation}']+=1
    if row["scope_class"]=="DEFERRED_OTHER_GATE" and relation=="same":
        continue
    rows.append(dict(path=path,classification=row["scope_class"],old=previous,old_actual=old.get(path),frozen=actual,
                     head=current.get(path),relation=relation))
gate_path=f"{w}/10_enhance_instruction/"
workflow_path=f"{w}/40_operator_workflows/agent_entry_prompts/"
identity_paths=[p for p in source if p.startswith("src/") or p.startswith("tests/") or p in ("pyproject.toml","uv.lock") or "/schema_drafts/" in p and p.endswith(".json")]
assert all(source[p]==current.get(p) for p in identity_paths)
expected_gate={p for p in revised if p.startswith(gate_path) and re.match(r"G\d\d/(06|07)_",p[len(gate_path):])}
expected_prompts={p for p in revised if p.startswith(workflow_path) and re.match(r"\d{2}_.*\.md",p[len(workflow_path):])}
listed={str(w/r["path"]) for r in inventory["entries"]}
extras=[]
for p,v in revised.items():
    direct=(p.startswith(gate_path+"G01/") and "/09_" in p
            or p.startswith(str(rd/"21_logical_data_design")) and bool(re.search(r"21_(00|23|40|41)",p))
            or any(token in p for token in ("e11_g01_discover_negative_diagnostics","e11_jcs_golden_vectors","e11_local_content_ref","schema_drafts/README.md")))
    if direct and p not in listed:
        extras.append(dict(path=p, frozen=v, historical_implementation=implementation.get(p),candidate=source.get(p)))
changes=git("diff","--name-only","ff38f224",candidate,"--","src","tests","pyproject.toml","uv.lock").splitlines()
abi=[dict(path=p,candidate=source.get(p),head=current.get(p)) for p in changes]
output=dict(review_head=git("rev-parse","HEAD"),acceptance=target,implementation=baseline,candidate=candidate,
            historical_inventory_commit=inventory["global_normative_source_full_sha"],counts=dict(stats),
            candidate_trees={path:git("rev-parse",f"{candidate}:{path}") for path in ("src","tests","uv.lock")},
            matched_identity_paths=len(identity_paths),deltas=rows,closure_extensions=extras,abi_paths=abi,
            gate_inventory={"discovered":len(expected_gate),"missing_from_historical_inventory":sorted(expected_gate-listed)},
            operator_inventory={"discovered":len(expected_prompts),"missing_from_historical_inventory":sorted(expected_prompts-listed)})
print(json.dumps(output,ensure_ascii=False,indent=2))
```

## 再現コード e11-g01-s09-r.py

```python
from math import ceil
import json
import numpy as np
from scipy.stats import binom, norm

def plan(k, fpr):
    r=np.arange(1,100001,dtype=np.int64)
    z=norm.isf(.05/k)
    metrics=[("P",.8,.90,True),("R",.8,.95,True),("FPR",.1,fpr,False)]
    powers={}
    cuts={}
    for label,threshold,alternative,lower in metrics:
        center=r*threshold
        delta=z*np.sqrt(r*threshold*(1-threshold))
        cutoff=(np.ceil(center+delta) if lower else np.floor(center-delta)).astype(int)
        cutoffs=cutoff
        probability=binom.sf(cutoff-1,r,alternative) if lower else binom.cdf(cutoff,r,alternative)
        cuts[label]=cutoffs
        powers[label]=probability
    mcse=max(ceil(a*(1-a)/.005**2) for _,_,a,_ in metrics)
    family_lower=1-(k/3)*sum(1-v for v in powers.values())
    i=np.flatnonzero((r>=mcse)&(family_lower>=.90))[0]
    chosen=int(ceil(r[i]/100)*100)
    j=chosen-1
    return dict(K=k,fpr_design=fpr,z=z,min_mcse=mcse,minimum=int(r[i]),chosen=chosen,
        family_pass_lb=family_lower[j],cutoffs={m:int(v[j]) for m,v in cuts.items()},
        per_comparison_power={m:v[j] for m,v in powers.items()},
        mcse={m:float(np.sqrt(a*(1-a)/chosen)) for m,_,a,_ in metrics})
for k in (18,27):
    for fpr in (.06,.07,.08,.09):
        print(json.dumps(plan(k,fpr)))

from scipy.stats import binom,norm
import numpy as np
for k,c in [(18,6),(27,9),(33,9)]:
 r=np.arange(1,50001)
 z=norm.isf(.05/k)
 weights=[("P",.8,.90,True,c),("R",.8,.95,True,c),("FPR",.1,.08,False,c)]
 if k==33: weights.append(("endpoint",.8,.90,True,6))
 cut={}
 prob={}
 for label,t,d,reject_low,number in weights:
  step=z*np.sqrt(r*t*(1-t))
  if reject_low:
   score=np.ceil(r*t+step).astype(int)
   exact=binom.isf(.05/k,r,t).astype(int)+1
   cts=np.maximum(score,exact)
   power=binom.sf(cts-1,r,d)
  else:
   score=np.floor(r*t-step).astype(int)
   exact=binom.ppf(.05/k,r,t).astype(int)-1
   cts=np.minimum(score,exact)
   power=binom.cdf(cts,r,d)
  cut[label]=cts
  prob[label]=power
 family=1-sum(number*(1-prob[label]) for label,_,_,_,number in weights)
 minr=int(r[np.flatnonzero((r>=3600)&(family>=.90))[0]])
 for R in (minr,5000,5600,5800,6000,10000):
  i=R-1
  print(k,R,"cutoffs",{m:int(v[i]) for m,v in cut.items()},"family_lb",round(family[i],6),
        "min_power",round(min(v[i] for v in prob.values()),6))
```

## 再現コード e11-g01-s09-oracle.py

```python
from fractions import Fraction as F
from itertools import product,combinations
from decimal import localcontext
import json
from ariadne.shared.serialization import jcs

def inv(x):
    n=len(x)
    x=[[F(a) for a in row]+[F(i==j) for j in range(n)] for i,row in enumerate(x)]
    for i in range(n):
        k=next(k for k in range(i,n) if x[k][i])
        x[i],x[k]=x[k],x[i]
        p=x[i][i]
        x[i]=[v/p for v in x[i]]
        for j in range(n):
            if j!=i:
                p=x[j][i]
                x[j]=[a-p*b for a,b in zip(x[j],x[i])]
    return [row[n:] for row in x]

def exact_ci(c,i,j,s):
    v=c[i][j]
    if s:
        precision=inv([[c[k][l] for l in s] for k in s])
        v-=sum(c[i][k]*precision[a][b]*c[l][j] for a,k in enumerate(s) for b,l in enumerate(s))
    return v==0

def mass_ci(m,i,j,s):
    for levels in product((0,1),repeat=len(s)):
        c=[sum(p for row,p in m.items() if row[i]==a and row[j]==b
               and all(row[k]==v for k,v in zip(s,levels))) for a,b in product((0,1),repeat=2)]
        if c[0]*c[3]!=c[1]*c[2]:
            return False
    return True

# The full latent DAG is a tree. Its unique path is open iff all noncolliders
# are unconditioned and the path collider M is conditioned. M has no descendants.
nodes=("X","M","Z","H")
idx={n:i for i,n in enumerate(nodes)}
# Rows of coefficients in exogenous coordinates H, Z, noise-X, noise-M.
coef=((2,0,1,0),(3,3,0,1),(0,1,0,0),(1,0,0,0))
cov=[[sum(a*b for a,b in zip(x,y)) for y in coef] for x in coef]
paths={("X","M"):("H",),("X","Z"):("H","M"),("X","H"):(),
       ("M","Z"):(),("M","H"):(),("Z","H"):("M",)}
def prob(d,p): return p if d else 1-p
mass={(x,m,z,h):F(1,4)*prob(x,F(1+8*h,10))*prob(m,F(1+4*h+4*z,10))
      for x,m,z,h in product((0,1),repeat=4)}
count=0
for (a,b),internal in paths.items():
    remainder=tuple(x for x in nodes if x not in (a,b))
    for n in range(3):
        for s in combinations(remainder,n):
            separated=any((p=="M" and p not in s) or (p!="M" and p in s) for p in internal)
            assert exact_ci(cov,idx[a],idx[b],[idx[p] for p in s])==separated,(a,b,s)
            assert mass_ci(mass,idx[a],idx[b],[idx[p] for p in s])==separated,(a,b,s)
            count+=1
print("full latent DAG faithfulness Gaussian+binary",count,"pair/conditioning cases per DGP")
for key in ("alpha","coefficient"):
    value={key:0.123456789}
    before=(jcs.canonical_bytes(value).decode(),jcs.digest(value))
    with localcontext() as context:
        context.prec=6
        after=(jcs.canonical_bytes(value).decode(),jcs.digest(value))
    assert before!=after
    print(json.dumps(dict(case="common JCS context sensitivity",value=value,default=before,decimal_precision_6=after)))
```
