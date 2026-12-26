# Contributing to Hardware Heroes 2.0

Thank you for helping improve this project.

## Ways to contribute

- Report bugs or suggest improvements
- Improve the documentation or website
- Test the Python script
- Submit code changes

## Set up the project

You need Python 3.9 or later. Clone the repository, install `psutil`, and run the script:

```bash
git clone https://github.com/abestech123HardwareHeroes2-0/HardwareHeroes-2.0.git
cd HardwareHeroes-2.0
python -m pip install psutil
python detect-hardware.py
```

On Windows, you can use the Python launcher:

```powershell
py -m pip install psutil
py detect-hardware.py
```

The website files are in the `site/` directory.

## Report a bug

Open an issue and describe what happened, how to reproduce it, and what you expected. Include your operating system and Python version when relevant. Do not post passwords, private keys, or other sensitive information.

## Submit a change

1. Create a branch for your change.
2. Make a focused update.
3. Test the script or check the website change in a browser.
4. Open a pull request against `main` and explain what you changed and how you tested it.

Please follow the project’s `CODE_OF_CONDUCT.md`. Report security vulnerabilities privately using the instructions in `SECURITY.md`.

## License

Contributions to this project are subject to its MIT License.
