### Project: FaceHard80 Python Port
### Session Persistence Context

#### Current Status
- **Core Functionality:** The full FaceHard80 program (v8.0) has been ported to Python. This includes the complete physics engine:
  - Ballistic Limits: NBL (`vlmt`), HBL (`vhol`), and EBL (`vebl`).
  - Obliquity Effects: 3-point interpolation for M-table and MS-table.
  - Scaling: Comprehensive Scaling Factor (`sc`) calculation based on `d` and armor type.
  - Post-Impact: Remaining velocity (`vrpr`) and shattered piece velocity (`vrshatns`) based on energy-loss models.
  - Damage Logic: Detailed determination of `nsbrk`, `brk`, and `bdydm`.
- **Project Structure:**
  - `facehard/`: Core package containing modular logic (`calculations.py`, `projectiles.py`, `constants.py`).
  - `main.py`: Interactive CLI entry point matching original Nathan Okun strings.
  - `tests/`: Unit and integration tests using `FacehardExcel v0.7.xlsx` as ground truth.
- **Naming Convention:** 
  - **BASIC symbols:** All-lowercase (e.g., `vlmt`, `normplugwt`, `bfract`).
  - **Internal/Agent variables:** PEP 8 snake_case.
- **Ground Truth:** Parity with `FacehardExcel v0.7.xlsx` and `FH80MAIN.BAS` has been verified.

#### Key Decisions & Pending Instructions
1. **Interaction Protocol (CRITICAL):**
   - **Separation of Concerns:** When a question is asked, provide the answer or analysis first.
   - **Wait for Confirmation:** DO NOT modify any project files (code, scripts, or config) unless explicitly ordered to "apply," "fix," "modify," or "create."
   - **Parity First (MANDATORY):** NEVER delete or replace original files (e.g., source code, ground truth files) until functional parity has been verified with tests AND the user has explicitly authorized the deletion. During refactoring or porting, create new implementations in a separate file (e.g., in `.junie/` or with a new name) or move the original file to `.junie/` for safekeeping.
   - **No Logic Fixes:** STRICTLY FORBIDDEN to apply ANY AND ALL "fixes" for runtime errors, logic "improvements," or "safety checks" (e.g., complex number handling, out-of-bounds guards) that were not part of the original QuickBASIC logic, unless specifically requested by the user.
   - **Documentation Exception:** I maintain write access to `.junie/session_context.md` and other documentation files to record decisions and status updates as part of the normal workflow.
   - **Terminal Commands:** Do not use redundant environment variables like `PYTHONPATH=.` when executing commands from the project root. Prepend environment variables only when they are functional (e.g., pointing to a non-default directory). In case you need to import project modules in a script located in a subdirectory (like `.junie/`), use:
     ```python
     import sys
     sys.path.append('/home/palm/PycharmProjects/facehard')
     ```
     This must be done **before** any imports from the `facehard` package.
   - **Notifications:** For tasks involving a single text/code file, simply notify that the work is done without extra verification commands unless requested.
   - **Answer Conciseness:** Provide the shortest possible answers. Avoid ALL background explanations, "How it works" sections, or contextual advice unless explicitly requested.
2. **Full Port Expectation:** The user expects a complete conversion of all logic from `FACEHARD80.exe` (and its source `.BAS` files). This includes not only the Ballistic Limit estimation but also the full post-impact physics engine (remaining velocity `VRPR`, shattered piece velocity `VRSHATNS`, damage logic, etc.). No deviations or "improvements" are allowed without permission.
3. **Naming & CLI Fidelity:** 
   - Retain original variable names but use **all-lowercase** (e.g., `vlmt`, `vhdam`, `normplugwt`) to maintain exact parity with the source code's internal logic symbols. Do not add underscores if they weren't in the original BASIC name.
   - Distinctly handle and label different limits: `NBL` (Navy Ballistic Limit), `HBL` (Holing Ballistic Limit), and `EBL` (Effective Ballistic Limit).
   - The CLI output text must match the original program's strings exactly to ensure user familiarity.
   - **Strict 1:1 Port:** All empirical "hacks" or non-original modifiers (e.g., decapping factors, arbitrary obliquity-based damage penalties) added during the NavWeaps analysis phase must be removed to ensure a pure 1:1 reproduction of the original FaceHard80 v8.0 logic.
4. **Excel Parity:** All calculations should mirror the formulas and coefficients found in the provided Excel workbook, which is the current ground truth.
5. **Modularization:** Core equations should be moved from the `FaceHard80` class to `facehard/calculations.py` for reusability.
6. **Code Style (MANDATORY for subsequent updates):**
   - **Colon Logic:** Prefer statements after a colon (`:`) to be on a new line, regardless of length.
   - **Comment Clutter Reduction:** Omit logic comments intended for the user (they will not be read). Comments for AI internal reasoning are permitted but should use abbreviated jargons to save space. Original QuickBASIC comments from the source must be strictly preserved.
7. **Projectile Mapping Corrections (Pending Implementation):**
   - **German 11"/52:** Must map to `GPR12` (ID 12).
   - **French 13.4"/50:** Must map to soft-cap `FPR4` (ID 4).
8. **Interaction Protocols:**
   - AI answers must be as concise as possible.
   - Omit unsolicited background explanations (e.g., "Why language X bans leading digits").
   - Strict "Wait for Confirmation" protocol: No code changes outside `.junie/` without explicit "Go ahead" or "Apply" commands.
   - For variables starting with numbers, use the underscore prefix (e.g., `_15_INCH`) for now.
9. **Data Model (NavWeaps Parser):**
   - `PenetrationData` is now a structured object with `RangePenetrations` list.
   - Fail-fast design: Direct attribute access, no `.get()` fallbacks for mandatory shell/armor properties.
   - Structured access: `data.ranges[i].br.nl`, `data.ranges[i].gr.ef`, etc.
   - Metadata extraction: Diameter and total weight are automatically parsed from HTML tables.
10. **Validation Solver:**
    - High-precision binary search (approx. 0.003" tolerance) is used for all "Reproduced" thickness calculations in Excel reports.
   - **Parameter Wrapping:** Function or class calls with more than 4 parameters should have arguments on separate lines (similar to `main.py:286`).
   - **Spacing between methods:** 1 empty line.
   - **Spacing between classes or standalone functions:** 2 empty lines.
   - **General code spacing:** No 2 consecutive empty lines inside functions or between general code blocks.
   - **Comments:** EXACTLY 2 spaces before all inline/end-of-line comments.
11. **British Projectile Context:**
    - **Greenboy Shells:** The 12" Mk 7 (`BPR_8`) was a product of the Greenboy project, but it is not necessarily the "only" historically correct property set for all large caliber Greenboy shells. The 15" Mk 5A (`BPR_9`) is another likely candidate despite its specific label. `BPR_13` (9.2" Greenboy) is a specialized Coast Defense variant but shares identical metallurgical constants ($A_{ed}/B_{ed}/C_{ed}$) with `BPR_8`.
    - **Post-1930 Shells:** `BPR_16` (labeled `14-16" POST-1930` in `FH80SBM1.BAS`) is the correct historical template for British 14" and 16" post-1930 shells (e.g., 16" Mk 1B/2B), representing the historian-vetted metallurgical model.
    - **Discrepancy Note:** Audit reports against the 15" Mk 3A Greenboy table show that while `BPR_9/10` provide better high-velocity fits, all standard templates diverge significantly (~3-4 inches) at striking velocities below 1800 fps.
7. **Application Status:** The "Colon Logic" and "Parameter Wrapping" changes have been partially applied to `main.py`. The "pdam no-op" logic was also updated in the last step.
8. **Naming Preferences:** 
   - For variables that must start with a number (e.g., caliber names), use an **underscore prefix** for the time being. Example: `_15_INCH`.

#### Environment Notes
- Python 3 environment.
- Dependencies: `pandas`, `openpyxl`, `beautifulsoup4`, `numpy` (for Excel reading, HTML parsing, and statistics).
- **Discrepancy Metrics:** Validation reports use **Absolute Percentage Error (APE)** with thresholds at 5%, 10%, 25%, and 50% for color-coding.
- **Physics Discrepancies:** Note that the French 13.4"/45 is labeled as 13.4"/50 and the German 15"/52 (SK C/34) is labeled as 15"/47 in some ground truth tables.
- `PYTHONPATH` should be set to the project root when running tests or scripts from subdirectories.
- **Reporting:** The discrepancy analysis tool (`save_discrepancies_excel_formatted.py`) generates multi-sheet Excel reports with both color-coded percentage errors and absolute (Actual vs Reproduced) values.
