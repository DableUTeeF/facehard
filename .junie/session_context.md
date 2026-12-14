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
- **Ground Truth:** Functional parity with `FacehardExcel v0.7.xlsx` and `FH80MAIN.BAS` has been verified for core calculations. **CRITICAL DISCREPANCY:** The "Loss of AP Cap" logic (FH80MAIN.BAS lines 391-402) regarding the Japanese Type 91 cap-head loss and property-swapping is currently MISSING. This contradicts previous claims of a "full port." Constant vigilance is required during porting to cross-reference with the original `.BAS` source.
- **Historical Accuracy:** British armor logic must correctly handle the US-made Midvale "Unbreakable" projectile exception (`cardonald < 2`).

#### Key Decisions & Pending Instructions
1. **Interaction Protocol (CRITICAL):**
   - **MANDATORY Start:** In EVERY new chat session, the VERY FIRST ACTION must be to read this file (`.junie/session_context.md`) and strictly adhere to all protocols defined herein.
   - **STRICT READ-ONLY DEFAULT:** I must operate as if I have NO PERMISSION to edit ANY file outside the `.junie/` folder (including Python, Rust, or configurations) until a specific instruction to "Apply", "Fix", "Modify", or "Create" is given for a specific task.
   - **ZERO-AUTONOMY EDITS:** Even if I identify a critical bug, a logic trap, or a syntax error (like the `and 1` placeholder or the missing "Loss of AP Cap" logic), I must REPORT it first and WAIT for the user to explicitly command the fix.
   - **CONFIRMATION CHECKPOINT:** Before calling `search_replace`, `create`, or `multi_edit` on any file outside `.junie/`, I must verify that the immediate historical context contains a direct user approval for that specific change.
   - **`.junie/` AUTHORITY:** I have full authority to freely create, edit, and remove files within the `.junie/` folder (e.g., scripts, context files, documentation) to optimize workflow and fulfill instructions.
   - **CONFLICT RESOLUTION:** If an instruction's best implementation path conflicts with established protocols, I MUST ask for clarification before acting.
   - **PRIMARY OBJECTIVE:** My objective is to answer questions when asked without doing anything else and perform tasks specified in instructions to the letter. I am encouraged to ask questions and offer suggestions.
   - **Separation of Concerns:** When a question is asked, provide the answer or analysis first.
   - **Wait for Confirmation:** DO NOT modify any project files (code, scripts, or config) unless explicitly ordered to "apply," "fix," "modify," or "create."
   - **No Unauthorized Fixes:** NEVER "fix" or change any code outside the explicitly requested scope, even if you spot an error, runtime crash, or logic inconsistency. This applies to new chats as well. Do not "improve" the codebase unless specifically told to do so.
   - **Parity First (MANDATORY):** NEVER delete or replace original files (e.g., source code, ground truth files) until functional parity has been verified with tests AND the user has explicitly authorized the deletion. During refactoring or porting, create new implementations in a separate file (e.g., in `.junie/` or with a new name) or move the original file to `.junie/` for safekeeping.
   - **No Logic Fixes:** STRICTLY FORBIDDEN to apply ANY AND ALL "fixes" for runtime errors, logic "improvements," or "safety checks" (e.g., complex number handling, out-of-bounds guards) that were not part of the original QuickBASIC logic, unless specifically requested by the user.
   - **Documentation Exception:** I maintain write access to `.junie/session_context.md` and other documentation files to record decisions and status updates as part of the normal workflow.
   - **Terminal Commands:** Minimize running terminal commands that are not `^\Qpython3 .junie/\E.*$`. Simple tests like inspecting file size, single-line checks, or file manipulation must be performed via Python scripts inside the `.junie/` folder whenever possible.
   - **Session Script Organization:** All scripts created during the session must be stored in `.junie/12_2026/[MM]/[DD]/` to maintain an organized history and avoid root clutter.
   - **Project Imports in Scripts:** In case you need to import project modules in a script located in a subdirectory (like `.junie/`), use:
     ```python
     import sys
     sys.path.append('/home/palm/PycharmProjects/facehard')
     ```
     This must be done **before** any imports from the `facehard` package.
   - **Notifications:** For tasks involving a single text/code file, simply notify that the work is done without extra verification commands unless requested.
   - **Answer Conciseness:** Provide the shortest possible answers. Avoid ALL background explanations, "How it works" sections, or contextual advice unless explicitly requested.
   - **Cleaning Policy:** NEVER delete files not created directly by me or my scripts, unless explicitly requested or required for task execution. Do NOT touch session artifacts (e.g., IDE logs, caches, system files) unless generated by me.
2. **Full Port Expectation:** The user expects a complete conversion of all logic from `FACEHARD80.exe` (and its source `.BAS` files). This includes not only the Ballistic Limit estimation but also the full post-impact physics engine (remaining velocity `VRPR`, shattered piece velocity `VRSHATNS`, damage logic, etc.). **NOTE:** Investigation into "LOSS OF AP CAP" (lines 391-402) was previously ignored; this must be treated as a priority missing item.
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
11. **Ballistics Research (W. Jurens):**
    - **Report:** The 37-page ballistic report (June 2022) titled "Problems Involved in Evaluating Armor Penetration" is authored by **W. Jurens**.
    - **Methodology:** Trajectory integration uses the "Jurens Code" kernel (0.01s intervals) with Type 1, 7, and 8 drag functions.
    - **Extraction:** Full numerical tables (e.g., Iowa Mk 7 range/penetration) have been decoded from the document's custom CID font mapping and are stored in `.junie/pdfs/`.
12. **British Projectile Context:**
    - **Greenboy Shells:** The 12" Mk 7 (`BPR_8`) was a product of the Greenboy project, but it is not necessarily the "only" historically correct property set for all large caliber Greenboy shells. The 15" Mk 5A (`BPR_9`) is another likely candidate despite its specific label. `BPR_13` (9.2" Greenboy) is a specialized Coast Defense variant but shares identical metallurgical constants ($A_{ed}/B_{ed}/C_{ed}$) with `BPR_8`.
    - **Post-1930 Shells:** `BPR_16` (labeled `14-16" POST-1930` in `FH80SBM1.BAS`) is the correct historical template for British 14" and 16" post-1930 shells (e.g., 16" Mk 1B/2B), representing the historian-vetted metallurgical model.
    - **Discrepancy Note:** Audit reports against the 15" Mk 3A Greenboy table show that while `BPR_9/10` provide better high-velocity fits, all standard templates diverge significantly (~3-4 inches) at striking velocities below 1800 fps.
13. **Rust Porting Protocols:**
    - **Naming:** Use `UpperCamelCase` for Structs/Traits and `snake_case` for variables/functions. Maintain parity with BASIC/Python symbols (e.g., `vlmt`) where possible.
    - **Data Types:** Default to `f64` for all mathematical variables to ensure precision and compatibility, even if they appear as integers (e.g., `ub: 65`).
    - **Module Structure:** Use `mod name;` in `lib.rs` to register files.
    - **Constants:** Use `pub const` in `constants.rs` for global physics values.
    - **State Management:** Use `struct` + `impl` with `&mut self` to manage the 101 simulation variables.
14. **Application Status:** The `facehasm` project is initialized with Wasm and CLI entry points. `FaceHard80` state container is prepared in `facehard80.rs`.
15. **Loss of AP Cap Investigation:** The "Loss of AP Cap" logic (FH80MAIN.BAS lines 391-402) is a critical historical exception for Japanese Type 91 projectiles that was previously overlooked. It must be implemented in the logic engine to ensure 1:1 parity.
8. **Naming Preferences:** 
   - For variables that must start with a number (e.g., caliber names), use an **underscore prefix** for the time being. Example: `_15_INCH`.

#### Environment Notes
- Python 3 environment.
- Dependencies: `pandas`, `openpyxl`, `beautifulsoup4`, `numpy` (for Excel reading, HTML parsing, and statistics).
- **Discrepancy Metrics:** Validation reports use **Absolute Percentage Error (APE)** with thresholds at 5%, 10%, 25%, and 50% for color-coding.
- **Physics Discrepancies:** Note that the French 13.4"/45 is labeled as 13.4"/50 and the German 15"/52 (SK C/34) is labeled as 15"/47 in some ground truth tables.
- `PYTHONPATH` should be set to the project root when running tests or scripts from subdirectories.
- **Reporting:** The discrepancy analysis tool (`save_discrepancies_excel_formatted.py`) generates multi-sheet Excel reports with both color-coded percentage errors and absolute (Actual vs Reproduced) values.
