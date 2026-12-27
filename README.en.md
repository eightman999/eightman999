<p align="center">
  <a href="./README.md">JP 日本語</a>　 /　 <strong>EN English</strong>　 ·　 <a href="#github">Stats ↓</a>
</p>

[![eightman999 / Eito Hanawa’s desk at dusk, with a CRT computer and a sleeping cat](profile/workbench.svg)](https://eightman.dev/)

I'm **Eito Hanawa** (eightman), an information engineering student in Japan. I run Japanese language models on old graphics cards, bring Ukagaka desktop companions to the Mac, and write music in a language I built.

The あ, 桜 and 鈴 on the monitor above are set in [Singleline JP Font](https://github.com/eightman999/singleline-jp-font), a bitmap font I designed for small screens. It covers 2,584 characters in two sizes (18 and 24 px), including all the Jōyō kanji. [See the type specimen](https://github.com/eightman999/singleline-jp-font/blob/main/fonts/preview.png) · [BOOTH](https://furinlab.booth.pm/items/9050447)

## Try these in your browser

<p align="center">
  <a href="https://eightman999.com/uzume_player.html"><img width="32%" src="profile/uzume.svg" alt="Edit a score and play it in Uzume"></a>
  <a href="https://oisint.com/DEMO"><img width="32%" src="profile/oisint.svg" alt="Explore your dining preferences with four questions in OISINT"></a>
  <a href="https://jimoto-no-llm.github.io/bench-of-us/"><img width="32%" src="profile/bench.svg" alt="Compare GPU measurements on Bench of Us"></a>
</p>

- **[Uzume](https://eightman999.com/uzume_player.html)** lets you write notes and chords in code. Pick a sample score, change one note, then compile and play it back.
- **[OISINT](https://oisint.com/DEMO)** maps what matters to you when picking a restaurant. Choose a dining scenario and answer four questions. [TypeScript source](https://github.com/eightman999/OISINT-nextgen)
- **[Bench of Us](https://jimoto-no-llm.github.io/bench-of-us/)** lets you look up a GPU or model and compare generation speeds that our community measured on their own machines.

## Experiments on my desk

### What can an old GPU still do?

I'm working with [Jimoto no LLM](https://github.com/jimoto-no-llm) on [ScrapGpuLibrary](https://github.com/jimoto-no-llm/ScrapGpuLibrary) to see which AI workloads a GeForce GT 430 or GT 710 can handle. I document hardware setups in [SalvagedComputing](https://github.com/eightman999/SalvagedComputing) and build tools for repeating benchmarks across systems in [YLSB](https://github.com/eightman999/YLSB).

<details>
<summary><strong>If I switch models, will my agent remember that I like roasted green tea?</strong></summary>

[Kamimusuhi](https://github.com/eightman999/kamimusuhi) is my Rust and SQLite experiment in tracing a memory back to the conversation that created it. The [local demo](https://github.com/eightman999/kamimusuhi/blob/master/scripts/demo-local.py) switches between mock backends and restarts the service to check which records survive and whether they leak into another conversation. It runs without model weights or API keys.

</details>

<details>
<summary><strong>How often does changing the inference engine on a Mac change the answer?</strong></summary>

For my [Open Jev port](https://github.com/eightman999/open-jev-coreml), I compared 2,000 decisions across 400 examples on an M2 Max. The Core ML FP16 and PyTorch versions agreed **99.65%** of the time. I measured accuracy against the ground truth separately. With longer inputs, PyTorch on MPS was faster.

</details>

<details>
<summary><strong>Can a small Japanese model follow a plot?</strong></summary>

I use my Python toolkit [novllm](https://github.com/eightman999/novllm-public) to prepare Japanese fiction datasets, fine-tune models with LoRA and check how closely the stories follow a plot outline. The [150M J-Eucalyptus models](https://huggingface.co/eightman999/j-eucalyptus-v3v4-150m-ja) are on Hugging Face.

</details>

## Everyday apps

- [**Ourin / 桜鈴**](https://github.com/eightman999/Ourin) brings Ukagaka companions to the Mac desktop. I wrote it in Swift. [Get the beta](https://furinlab.booth.pm/items/9050140)
- [**DiffLoupe**](https://github.com/eightman999/DiffLoupe) compares files and folders side by side on macOS.
- [**WattTime**](https://play.google.com/store/apps/details?id=com.furinlab.eightman.watttime) is an Android app for converting microwave cooking times. Three minutes at 600 W becomes three minutes and 36 seconds at 500 W.

[More projects](https://eightman.dev/works/) · [All repositories](https://github.com/eightman999?tab=repositories)

## GitHub

<!-- stats:start -->
![Active days, longest streak and weekly contributions over 52 weeks](profile/weeks-en.svg)

**309 public repositories** excluding forks · **★ 54** · 2026-12-27 UTC

![Language shares use code bytes across the 157 repositories GitHub could classify.](profile/languages-en.svg)

Language shares use code bytes across the 157 repositories GitHub could classify.

<details>
<summary>All 28 languages</summary>

| Language | Code (B) | Share |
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

### Top 8 repositories by disk usage

| Repository | Primary | Disk (KB) |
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
<summary>Repository counts by disk usage</summary>

![Repository counts by disk usage](profile/sizes-en.svg)

</details>

[**View sizes for all 473 public repositories, including 164 forks →**](./profile/repositories.en.md)
<!-- stats:end -->

## Community

I help run [地元のLLM (Jimoto no LLM)](https://github.com/jimoto-no-llm), a Japanese community for people running AI locally. We host meetups and beginner workshops, compare hardware setups and share the experiments that went wrong, too.

[eightman.dev](https://eightman.dev/) · [eightman’s room](https://www.eightman999.com/) · [Furin Lab](https://www.furinlab.com/) · [Hugging Face](https://huggingface.co/eightman999) · [X](https://x.com/eightman999)

[GitHub Sponsors](https://github.com/sponsors/eightman999) helps cover hosting and API costs.
