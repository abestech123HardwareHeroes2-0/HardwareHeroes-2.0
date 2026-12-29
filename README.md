# Hardware Heroes 2.0

A lightweight Python hardware-information tool with a responsive GitHub Pages website. The command-line utility reports basic details about the computer where it runs, including processor, core/thread counts, memory, and operating system.

## Live website

[Open Hardware Heroes 2.0](https://abestech123hardwareheroes2-0.github.io/HardwareHeroes-2.0/)

## What it reports

- Processor name (when available)
- Physical CPU cores and logical threads
- Total installed memory
- Operating system and release

> **Privacy note:** The website cannot inspect a visitor’s hardware. To see hardware details, run the Python script locally on the computer you want to inspect. Running it in GitHub Actions reports information about the hosted runner instead.

## Requirements

- Python 3.9 or later
- `psutil`
- A terminal/command prompt

## Install and run

Clone the repository and change into its directory:

```bash
git clone https://github.com/abestech123HardwareHeroes2-0/HardwareHeroes-2.0.git
cd HardwareHeroes-2.0
```

Install the dependency and run the script:

```bash
python -m pip install psutil
python detect-hardware.py
```

On Windows, if `python` is not recognized, use the Python launcher:

```powershell
py -m pip install psutil
py detect-hardware.py
```

The report is printed in your terminal. If the script says `psutil` is missing, install it with the command above using the same Python interpreter you use to run the script.

## Example output

The values below are illustrative; your results will depend on the computer where you run the script.

```text
Hardware Detection Results:
---------------------------
CPU: Example Processor
CPU Cores: 8
CPU Threads: 16
RAM: 16.00 GB
Operating System: Example OS 1.0
```

## Website deployment

The website files are in the [`site/`](site/) directory. GitHub Actions deploys that directory to GitHub Pages when changes are pushed to the `main` branch; deployment can also be started manually from the repository’s **Actions** tab. See [the deployment workflow](.github/workflows/deploy.yml).

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for the full terms.
