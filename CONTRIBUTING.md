# Contributing to BhashaTTS

Thank you for your interest in contributing to **BhashaTTS**.

BhashaTTS is an open-source project focused on Bengali text-to-speech (TTS). Contributions from developers, researchers, Bengali language enthusiasts, and testers are welcome.

This guide explains how to get involved, discuss ideas with the maintainer, report problems, and submit code.

## 1. Ways to contribute

You do not need to be an expert in every part of TTS to help. You can contribute by:

- Fixing bugs and improving existing code
- Improving Bengali text normalization and pronunciation
- Working on speech generation, model integration, or inference performance
- Preparing, validating, or documenting datasets (only use data you have permission to share)
- Testing on different operating systems and hardware
- Improving documentation, examples, and installation instructions
- Reporting reproducible issues and suggesting features

If you are unsure where to start, open an issue and briefly introduce your skills and interests.

## 2. Before you start

1. Read the project README and review the existing issues and pull requests.
2. Check whether someone is already working on the task.
3. For a significant change, open an issue or discussion first so we can agree on the approach.
4. Do not commit datasets, model weights, credentials, private recordings, or other large/restricted files unless the maintainer has explicitly approved it.

## 3. Set up your development copy

Replace the example commands below if the project later documents a different setup.

```bash
# Fork the repository on GitHub, then clone your fork
git clone https://github.com/<your-github-username>/BhashaTTS.git
cd BhashaTTS

# Keep the original repository as the upstream remote
git remote add upstream https://github.com/codermahidul/BhashaTTS.git

# Create a branch for your contribution
git switch -c feature/short-description
```

Follow the installation and setup instructions in the repository README. Before changing code, run the existing tests if a test suite is available.

## 4. Make a contribution

- Keep each pull request focused on one change.
- Follow the style and structure already used in the codebase.
- Add or update tests when your change affects behaviour.
- Update documentation when setup, usage, configuration, or output changes.
- Do not include unrelated formatting changes.
- Never commit API keys, passwords, access tokens, personal data, or private audio.
- For Bengali text/audio examples, explain the language, dialect or accent where relevant, and ensure you have permission to distribute the material.

Use clear commit messages, for example:

```text
fix: handle Bengali punctuation in text normalization
docs: clarify local setup instructions
test: add Bengali number normalization cases
```

## 5. Run checks and submit a pull request

Run the checks that apply to your change. For example, if the project provides tests:

```bash
# Use the test command documented by the project
pytest
```

Do not add a new test framework or dependency just for a small contribution without discussing it first.

Then push your branch:

```bash
git push -u origin feature/short-description
```

Open a Pull Request against the `master` branch of `codermahidul/BhashaTTS`.

Include the following in your pull request description:

- **What changed:** A short summary
- **Why:** The problem this solves or the value it adds
- **How to test:** Exact steps or commands
- **Evidence:** Logs, screenshots, or short audio samples when useful (do not upload private or unlicensed recordings)
- **Related issue:** Link it if one exists

The maintainer may ask questions or request changes before merging. Please keep the discussion respectful and focused on the technical work.

## 6. Discuss an idea or ask to collaborate

To propose a feature, research direction, dataset contribution, or broader collaboration:

1. Open a GitHub issue describing the idea and the problem it addresses.
2. Explain what you would like to work on and your relevant experience.
3. Mention any model, dataset, compute, or licensing requirements.
4. Wait for feedback before investing significant effort or submitting a large change.

For direct collaboration, contact the maintainer through the contact method listed on the GitHub profile or repository. Do not assume that an issue or pull request is a private communication channel.

When introducing yourself, you can use this template:

> Hi Mahidul,
>
> I'm interested in contributing to BhashaTTS. My background is in [your skills or experience].
>
> I'd like to help with [specific area or issue]. I've reviewed the repository and would appreciate your guidance on the best place to start.
>
> GitHub: [your profile]
>
> Thank you!

## 7. Dataset, voice, and licensing principles

BhashaTTS may involve text, speech recordings, speaker information, and trained model files. Please take extra care:

- Only contribute recordings that you created or are explicitly licensed to redistribute.
- Obtain informed permission from every identifiable speaker before collecting or sharing their voice.
- State the source and license of datasets, checkpoints, and other assets.
- Do not upload scraped, copyrighted, confidential, or personal recordings without permission.
- Do not present a synthetic voice as a real person's recording.
- Include relevant attribution and usage restrictions.

If you are uncertain whether an asset can be shared, ask the maintainer before uploading it.

## 8. Community expectations

Be respectful, constructive, and patient. Critique code and ideas, not people. Share enough technical detail for others to reproduce a problem. Harassment, spam, and knowingly submitting malicious code or data are not acceptable.

## 9. Questions?

Open an issue in the repository for project-related questions. For security vulnerabilities, do not publish exploit details in a public issue; contact the maintainer privately through a verified contact channel.

Thank you for helping make Bengali speech technology more accessible.

— **Mahidul Islam**  
Maintainer, BhashaTTS
