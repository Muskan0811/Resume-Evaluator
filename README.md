# Resume Evaluator

An LLM-powered tool that compares resumes against a job description and ranks candidates by match score.

Built with Python, Groq, and Pydantic as part of my AI engineering learning journey.

## How it works

1. **Job description parsing.** The job description is sent to the model, which returns JSON with the role, required skills, preferred skills, minimum experience, education requirements, and responsibilities. A Pydantic schema (`JobD`) validates it.
2. **Reading resumes.** PDF and DOCX files are read as plain text using `pypdf` and `python-docx`.
3. **Resume parsing.** The model converts each resume's text into a common structure (`Resume`, with a nested `Experience` class), so every candidate has the same format regardless of layout.
4. **Matching.** The parsed job description and parsed resume are sent to the model, which returns a validated `MatchResult`: a score from 0 to 100, matching skills, missing skills, whether the experience requirement is met, a short verdict, and its reasoning.
5. **Ranking.** Candidates are sorted by score, the top 2 and bottom 2 are printed, and all results are saved to `results.json`.

## Concepts used

- API keys stored in a `.env` file and loaded with `python-dotenv`
- System prompts to set the model's role (HR assistant, resume parser)
- Temperature set to 0 for consistent extraction and scoring
- JSON mode (`response_format`) for machine-readable output
- Pydantic schemas for validating model output
- Rate-limit handling with pauses between calls

## Project structure

```
Resume-Evaluator/
├── .gitignore
├── README.md
└── day4/
    ├── resume_eval.py
    └── resumes/        # your own resumes (not tracked by git)
```

## Setup

1. Clone the repo and create a virtual environment:
   ```bash
   git clone https://github.com/Muskan0811/Resume-Evaluator.git
   cd Resume-Evaluator
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install groq pydantic python-dotenv pypdf python-docx
   ```
3. Create a `.env` file in the repo root:
   ```
   GROQ_API_KEY=your_key_here
   ```
   You can get a key from the [Groq console](https://console.groq.com).
4. Create a `day4/resumes/` folder and add `.pdf` or `.docx` resumes.

## Usage

```bash
python day4/resume_eval.py
```

The script prints each candidate's score, verdict, reasoning, and matching and missing skills, then shows the top 2 and bottom 2 candidates. Full results are written to `day4/results.json`.

The job description is currently hardcoded in `resume_eval.py`. Replace the `job_description` text to evaluate against a different role.

## Limitations

- The match score is the model's judgment, not a calculated metric. Use it to decide what to read first, not to make hiring decisions.
- Scanned PDFs (images with no text layer) are not supported.
- Resumes are read from a local folder. There is no upload interface yet.

## Next steps

- Web interface for uploading a job description and resumes
- Better error handling for malformed model output and unreadable files
- A separate system prompt for the scoring step

## Privacy

Don't commit real resumes. The `resumes/` folder and `.env` are excluded through `.gitignore`.
