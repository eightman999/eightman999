<p align="center">
  <strong>JP 日本語</strong>　 /　 <a href="./README.en.md">EN English</a>　 ·　 <a href="#github">統計 ↓</a>
</p>

[![eightman999 / Eito Hanawa の作業机。夕暮れの窓辺にブラウン管のパソコンと眠る猫。](profile/workbench.svg)](https://eightman.dev/)

日本の大学で情報工学を学んでいる **eightman** です。古いグラフィックボードで日本語の AI を動かしたり、Mac に「伺か」を連れてきたり、自分で作った言語で曲を書いたりしています。

上のモニターに映る「あ」「桜」「鈴」は、自作の書体です。[Singleline JP Font](https://github.com/eightman999/singleline-jp-font) には、常用漢字を含む 2,584 文字を 18px と 24px の2サイズで収録しています。[字形見本](https://github.com/eightman999/singleline-jp-font/blob/main/fonts/preview.png) · [BOOTH](https://furinlab.booth.pm/items/9050447)

## ブラウザで遊べるもの

<p align="center">
  <a href="https://eightman999.com/uzume_player.html"><img width="32%" src="profile/uzume.svg" alt="Uzume で楽譜を編集して演奏する"></a>
  <a href="https://oisint.com/DEMO"><img width="32%" src="profile/oisint.svg" alt="OISINT の4問で店選びの好みを調べる"></a>
  <a href="https://jimoto-no-llm.github.io/bench-of-us/"><img width="32%" src="profile/bench.svg" alt="Bench of Us で GPU ごとの実測値を比べる"></a>
</p>

- **[Uzume](https://eightman999.com/uzume_player.html)** は、音符や和音をコードで書ける音楽言語です。サンプルの譜面を一音だけ変えて、コンパイルして再生できます。
- **[OISINT](https://oisint.com/DEMO)** では、外食の場面を選んで4問に答えると、店選びで大事にしていることが「味覚航海図」になります。[ソースコード（TypeScript）](https://github.com/eightman999/OISINT-nextgen)
- **[Bench of Us](https://jimoto-no-llm.github.io/bench-of-us/)** で、自分の GPU や気になるモデルを検索。「地元のLLM」のメンバーが手元のマシンで測った生成速度を比べられます。

## 手元で試したこと

### 古い GPU にも、まだ任せられる仕事はある？

GeForce GT 430 や GT 710 で、今の AI の計算をどこまで引き受けられるか。[地元のLLM](https://github.com/jimoto-no-llm) で [ScrapGpuLibrary](https://github.com/jimoto-no-llm/ScrapGpuLibrary) を共同開発しています。実験に使う機材の構成は [SalvagedComputing](https://github.com/eightman999/SalvagedComputing) に、環境を変えて測り直すためのツールは [YLSB](https://github.com/eightman999/YLSB) にまとめています。

<details>
<summary><strong>モデルを替えても「ほうじ茶が好き」と伝えたことは残る？</strong></summary>

[かみむすび](https://github.com/eightman999/kamimusuhi) は、会話のどの発言から何を覚えたかをたどる、Rust と SQLite の実験です。[ローカルデモ](https://github.com/eightman999/kamimusuhi/blob/master/scripts/demo-local.py) では、推論先の切り替えと再起動を模擬し、必要な記録は残るか、別の会話に混ざらないかを確かめます。モデルのダウンロードも API キーも不要です。

</details>

<details>
<summary><strong>Mac で推論の仕組みを変えると、答えも変わる？</strong></summary>

[Open Jev の移植実験](https://github.com/eightman999/open-jev-coreml) では、M2 Max で 400 件、計 2,000 回の判定を比べました。Core ML の FP16 版と PyTorch 版が同じ答えを出した割合は **99.65%**。正解と照合した精度は別に測っています。入力が長いと PyTorch の MPS 版のほうが速くなりました。

</details>

<details>
<summary><strong>小さな日本語モデルは、筋書きどおりに小説を書ける？</strong></summary>

Python 製の [novllm](https://github.com/eightman999/novllm-public) で学習用の文章を整え、LoRA で追加学習し、生成した物語が指定した筋書きに沿うかを調べています。日本語モデル [J-Eucalyptus の 150M 版](https://huggingface.co/eightman999/j-eucalyptus-v3v4-150m-ja) を公開しています。

</details>

## 普段使いのアプリ

- [**桜鈴 / Ourin**](https://github.com/eightman999/Ourin)　Mac のデスクトップで「伺か」のキャラクターと過ごすための Swift 製アプリです。[ベータ版を入手](https://furinlab.booth.pm/items/9050140)
- [**DiffLoupe**](https://github.com/eightman999/DiffLoupe)　2つのファイルやフォルダを Mac で左右に並べて見比べます。
- [**WattTime**](https://play.google.com/store/apps/details?id=com.furinlab.eightman.watttime)　レンジの加熱時間を換算する Android アプリです。600W で3分なら、500W で3分36秒。

[作品をもっと見る](https://eightman.dev/works/) · [リポジトリ一覧](https://github.com/eightman999?tab=repositories)

## GitHub

<!-- stats:start -->
![52週間の活動日数、最長連続日数と週別の貢献数](profile/weeks-ja.svg)

**公開リポジトリ 309 件**（フォーク除外）・ **★ 54** ・ 2026-12-27 UTC

![GitHub が言語を判定できた 157 件のコードをバイト数で集計しました。](profile/languages-ja.svg)

GitHub が言語を判定できた 157 件のコードをバイト数で集計しました。

<details>
<summary>全28言語の内訳</summary>

| 言語 | コード (B) | 割合 |
| --- | ---: | ---: |
| Python | 17,811,499 | 28.27% |
| HTML | 14,337,491 | 22.76% |
| Rust | 9,498,373 | 15.08% |
| Swift | 6,412,146 | 10.18% |
| TypeScript | 4,211,737 | 6.69% |
| Lean | 2,815,212 | 4.47% |
| Kotlin | 2,120,380 | 3.37% |
| C++ | 2,030,309 | 3.22% |
| PLpgSQL | 1,015,564 | 1.61% |
| C# | 834,781 | 1.33% |
| JavaScript | 727,535 | 1.15% |
| Java | 440,342 | 0.70% |
| Shell | 337,829 | 0.54% |
| Jupyter Notebook | 116,218 | 0.18% |
| C | 104,120 | 0.17% |
| CSS | 99,186 | 0.16% |
| Objective-C++ | 39,043 | 0.06% |
| Makefile | 12,237 | 0.02% |
| CMake | 11,747 | 0.02% |
| Vue | 10,513 | 0.02% |
| Standard ML | 1,836 | &lt;0.01% |
| Perl | 1,635 | &lt;0.01% |
| PowerShell | 1,247 | &lt;0.01% |
| Batchfile | 1,032 | &lt;0.01% |
| Ruby | 977 | &lt;0.01% |
| SCSS | 805 | &lt;0.01% |
| Dockerfile | 439 | &lt;0.01% |
| Objective-C | 253 | &lt;0.01% |

</details>

### 容量上位のリポジトリ 8 件

| リポジトリ | 主言語 | 容量 (KB) |
| --- | --- | ---: |
| [kamimusuhi](https://github.com/eightman999/kamimusuhi) | Rust | 227,965 |
| [Kodukaityou_APP](https://github.com/eightman999/Kodukaityou_APP) | Swift | 208,925 |
| [Takamimusuhi](https://github.com/eightman999/Takamimusuhi) | Python | 132,674 |
| [Ourin](https://github.com/eightman999/Ourin) | Swift | 113,825 |
| [DevDay-Community-Hackathon](https://github.com/eightman999/DevDay-Community-Hackathon) | HTML | 98,134 |
| [Novel_reader_app](https://github.com/eightman999/Novel_reader_app) | HTML | 63,415 |
| [Amatsukaze](https://github.com/eightman999/Amatsukaze) | Python | 57,451 |
| [jp-law-lean](https://github.com/eightman999/jp-law-lean) | Lean | 52,412 |

<details>
<summary>容量ごとの件数</summary>

![容量ごとの件数](profile/sizes-ja.svg)

</details>

[**全473件のサイズ表（フォーク164件含む） →**](./profile/repositories.md)
<!-- stats:end -->

## 地元のLLM

[地元のLLM](https://github.com/jimoto-no-llm) の運営に参加しています。ローカル AI の勉強会や初心者向けの会を開き、試した構成や、うまくいかなかった結果も持ち寄っています。

[eightman.dev](https://eightman.dev/) · [eightmanのお部屋](https://www.eightman999.com/) · [Furin Lab](https://www.furinlab.com/) · [Hugging Face](https://huggingface.co/eightman999) · [X](https://x.com/eightman999)

[GitHub Sponsors](https://github.com/sponsors/eightman999) からサーバー代や API 利用料をご支援いただけます。
