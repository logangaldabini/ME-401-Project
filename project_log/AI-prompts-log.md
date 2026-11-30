# ME 401 — AI Prompts Log

**Project:** Optimization of Hydrothermal Carbonization Temperature for Energy Recovery from Spent Coffee Grounds  
**Project Track:** B — Hydrothermal Carbonization  
**AI tool:** ChatGPT

This log summarizes the project-related AI interactions recorded in our conversation. Prompts are quoted where practical; long prompts and attachments are summarized where indicated. Reflections are drafted for team review, and the log does not represent a record of independent experimental validation. Dates refer to the project sessions recorded in the conversation.

## Entry — 2026-11-01

**Context:** Beginning the semester project and reviewing the main project document and WS1 worksheet.

**Intent:** Find a project that would meet the course requirements without being too complicated to model.

**Prompt:**

[ChatGPT]

> I need to come up with a project first but we will complete this assignment after, brainstorm some ideas for the project

----

[ChatGPT — follow-up]

> dont just do refrigeration ones think of simple ideas

----

**Response Summary:** ChatGPT suggested several mechanical engineering projects involving energy systems, heat transfer, vehicle efficiency, and refrigeration. The ideas were compared based on modeling difficulty, data availability, and opportunities for optimization.

**What I Did With It:** I used the suggestions to narrow down the type of project I wanted to pursue rather than committing to the first recommendation.

**Reflection:** AI was useful for brainstorming, but the first response was too focused on refrigeration. Giving it more specific direction helped produce a wider range of manageable ideas.

## Entry — 2026-11-01

**Context:** Selecting a topic under Project Track B, hydrothermal carbonization.

**Intent:** Identify a specific feedstock and research question that could be evaluated using a Python model.

**Prompt:**

[ChatGPT]

> give some ideas for project track b

----

[ChatGPT — follow-up]

> why did we land on coffee grounds as oposed to other things

----

[ChatGPT — follow-up]

> why cant we just do food waste

----

[ChatGPT — follow-up]

> yea lets switch to food waste

----

[ChatGPT — follow-up]

> scratch that no pivot lets stay with the spent coffee grounds

----

**Response Summary:** The model suggested comparing feedstocks or optimizing HTC operating conditions. It explained that spent coffee grounds provided a more narrowly defined feedstock than mixed food waste and suggested optimizing temperature for net energy recovery.

**What I Did With It:** I considered switching to mixed food waste but ultimately decided to keep spent coffee grounds and focus on the effect of processing temperature.

**Reflection:** Keeping the scope small makes the assumptions and results easier to understand. AI helped compare the options, but the final choice was based on the type of analysis I wanted to complete.

## Entry — 2026-11-01

**Context:** Completing the project planning worksheet (WS1).

**Intent:** Break the project into manageable tasks and establish a schedule for completing the work.

**Prompt:**

[ChatGPT]

> complete the "WS1 proj planning" assignment

----

[ChatGPT — follow-up]

> write me a summary of what our project is and why its important

----

[ChatGPT — follow-up]

> give me the dates with descriptions to add to my calendar

----

**Response Summary:** ChatGPT drafted the planning worksheet, estimated 35 hours of work across eight milestones, and identified potential challenges and mitigation strategies. It also provided a project summary and calendar event descriptions.

**What I Did With It:** I used the proposed milestones as the planning basis for the project. The original worksheet required an actual calendar screenshot, which the AI-generated schedule did not replace.

**Reflection:** Breaking the project into smaller tasks helped clarify the order of research, model development, analysis, and report writing. The suggested dates were personal deadlines rather than confirmed course deadlines.

## Entry — 2026-11-03

**Context:** Developing the pseudocode before implementing the computational model.

**Intent:** Establish the model inputs, governing equations, calculation sequence, and outputs before writing Python code.

**Prompt:**

[ChatGPT — assignment instructions]

> Turn in a screenshot, picture, or document detailing your pseudocode for the main project

----

[ChatGPT — follow-up]

> give a summary of what to write because it has to be handwritten

----

[ChatGPT — follow-up]

> Here is the example file

The instructor's example pseudocode was attached for reference.

----

**Response Summary:** The AI first organized the model into basic calculation steps, then revised the pseudocode to follow the instructor's example more closely. It included input variables, dry biomass and water masses, hydrochar yield, sensible heating, heat recovery, temperature optimization, and sensitivity analysis.

**What I Did With It:** I used the shorter pseudocode as the basis for the handwritten version and as a guide for the calculation sequence in our Python model.

**Reflection:** Writing the calculation sequence before coding made it easier to see how the different equations connect. The instructor's example also helped show where the original pseudocode needed more mathematical detail.

## Entry — 2026-11-15

**Context:** Testing the initial Python energy balance model and checking the results from a previous assignment.

**Intent:** Run the existing script, verify its output, and generate graphs and data tables for comparison.

**Prompt:**

[ChatGPT — excerpt; full Python script and screenshot attached in the conversation]

> Run the code and give outputs as a data table and graph then verify the data table I got.

The supplied script used 100 kg of wet spent coffee grounds, 60% moisture, 50% heat recovery, a temperature range of 180–260°C, and assumed hydrochar yield and heating-value arrays. The sensitivity analysis varied moisture content and heat recovery effectiveness.

----

**Response Summary:** ChatGPT executed the calculations, generated temperature and sensitivity tables, and produced graphs. It reproduced all 25 sensitivity values and the base-case result of 583.51 MJ at 180°C. It also showed a sample hand calculation for the optimum.

**What I Did With It:** I retained this model and its outputs as the reference for our final report and presentation. The assumed input values were kept separate from published experimental data.

**Reflection:** AI was helpful for checking the numerical output and creating plots. Matching calculations does not mean the physical assumptions are correct, so the results still need to be described as preliminary model predictions.

## Entry — 2026-11-29

**Context:** Planning the final five-minute presentation.

**Intent:** Organize the project's motivation, methods, results, and reflection according to the presentation planning worksheet.

**Prompt:**

[ChatGPT — paraphrase of the supplied Final Presentation Planning Worksheet]

Complete the presentation planning worksheet using our HTC project. Summarize the objective, methods, results, connections to thermal/fluid courses, challenges, future work, and plan slides that fit within five minutes.

----

**Response Summary:** ChatGPT drafted responses for each worksheet section and proposed a six-slide outline. It emphasized the mass and energy balances, the temperature optimization graph, and the moisture and heat recovery sensitivity results.

**What I Did With It:** I used the outline as a starting point for deciding what information was most important to explain during the presentation.

**Reflection:** The five-minute time limit makes it important to focus on the engineering question and main findings rather than explaining every line of code or every detail of HTC chemistry.

## Entry — 2026-11-29

**Context:** Reviewing the requirements for the final semester project submission.

**Intent:** Determine what still needed to be completed and how the remaining work related to the grading rubric.

**Prompt:**

[ChatGPT]

> Now do this one: figure out what we need for the final submission

The ME 401 main project document and grading rubric were provided again.

----

**Response Summary:** ChatGPT identified the final PDF report, GitHub repository, and AI documentation as required deliverables. It compared our progress with the rubric and highlighted the need to explain the model assumptions, show supporting figures, and make the analysis reproducible.

**What I Did With It:** I used the requirements breakdown to identify what still needed attention in the report and repository.

**Reflection:** AI was useful for organizing the rubric into specific tasks. It was still important to compare those suggestions with the instructor's actual requirements instead of assuming every suggested addition was mandatory.

## Entry — 2026-11-29

**Context:** Preparing an initial final report and exploring whether published data could improve the model.

**Intent:** Assemble the final report, supporting code, figures, and documentation.

**Prompt:**

[ChatGPT]

> complete assignment

----

**Response Summary:** ChatGPT prepared a separate draft using literature-based inputs, additional process water, and a different temperature range of 150–210°C. This produced an alternative set of model results and a separate repository package.

**What I Did With It:** I did not retain that alternative model for the final analysis. During the later report revision, I directed ChatGPT to return to the original script so the report and presentation would match the previous assignment.

**Reflection:** This interaction showed how a broad prompt can lead AI to change the scope or assumptions without enough direction. Even potentially useful improvements can create inconsistencies if they are not made throughout the entire project and explicitly approved.

## Entry — 2026-11-29

**Context:** Reviewing the team's existing six-page technical report.

**Intent:** Check the report against the project requirements and identify missing content or calculation inconsistencies.

**Prompt:**

[ChatGPT]

> Here is our document check the rubric and requiremnets for this assignment and let me know if we are missing anything take you rtime with the analysis

The team's PDF report was attached.

----

**Response Summary:** ChatGPT identified missing figures, incomplete citations, an unfinished GitHub link, and inconsistencies in the heating-value equation and thermal energy calculations. It also pointed out that the dewatering comparison used different dry biomass quantities and that the report did not match the earlier 100 kg Python model.

**What I Did With It:** I used this review to identify what needed revision and provided the editable Word document for the next stage.

**Reflection:** The review was especially useful for identifying inconsistencies between equations, results, and assumptions. A well-written report is not enough if another person cannot reproduce the calculations.

## Entry — 2026-11-29

**Context:** Revising the final report in Word and reconciling it with the computational work already completed.

**Intent:** Improve the report while preserving the original Python script and the results from the previous assignment.

**Prompt:**

[ChatGPT]

> I will upload the document here as a word doc and you can make direct edits and input figures and whatever else onto it:

----

[ChatGPT — follow-up]

> make sure whatever you are doing is matching what our code wouldve outputted in the previous assignment dont pull legitament values if they dont directly match

----

**Response Summary:** ChatGPT revised the report to use the original 100 kg feedstock basis, 180–260°C temperature sweep, and 25 sensitivity scenarios. It added figures, governing equations, verification calculations, and limitations, while removing the incompatible results from the alternative model and earlier report.

**What I Did With It:** I retained the original computational approach for the final report. Published literature was used for background and context rather than being presented as the source of the assumed yield and heating-value inputs.

**Reflection:** This was an important lesson in maintaining consistency between code and documentation. Changing the model inputs just before submission would require rerunning the analysis and updating all dependent results. Clearly identifying the assumptions was more appropriate than mixing different model versions.

## Entry — 2026-11-29

**Context:** Comparing our revised technical report with the instructor's example report.

**Intent:** Improve the organization and presentation of our report without unnecessarily expanding the scope.

**Prompt:**

[ChatGPT]

> Here is the exmpale report we were given

The example HTC airship feasibility report was attached.

----

[ChatGPT — follow-up]

> The exmaple doesnt have a reference section so can I jusit delete ours

----

**Response Summary:** ChatGPT compared the example with our report and added a title page, table of contents, technical objectives, numbered equations, and an AI-assisted engineering reflection. It also noted that the example disclosed placeholder data and advised keeping our references because the written assignment specifically required citations.

**What I Did With It:** I used the example-aligned version as the working report and retained the reference section.

**Reflection:** An example is helpful for understanding the expected level of detail and organization, but it does not replace the written rubric. I also learned that preliminary assumptions can be presented transparently without claiming that the model has been experimentally validated.

## Entry — 2026-11-29

**Context:** Creating the final presentation from the report and original Python results.

**Intent:** Produce a simple presentation that fits the five-minute pitch and explains the project to classmates.

**Prompt:**

[ChatGPT]

> based on what the main project document says to do make the slides for a presentation make them simple so it doesnt look like AI generated them I will provide the example but you dont need to make a system map like they did

The instructor's example presentation was attached.

----

**Response Summary:** ChatGPT created an eight-slide PowerPoint with a five-minute timing plan, short bullets, equations, graphs, and speaker notes. It retained the original results of 180°C and 583.51 MJ and omitted the system map as requested.

**What I Did With It:** I used the slide deck as the working presentation based on the final report. The original graphs were retained to keep the slides consistent with the computational model.

**Reflection:** AI helped condense a longer technical report into a shorter presentation. Keeping the slides simple makes it easier to explain the engineering methods and results verbally rather than relying on large amounts of text.

## Entry — 2026-11-29

**Context:** Organizing the GitHub repository and preparing the AI documentation.

**Intent:** Recover the original Python script and make the project files easier to reproduce on another computer.

**Prompt:**

[ChatGPT]

> Do you have the python scripts that we used

----

[ChatGPT — follow-up]

> give me the script

----

**Response Summary:** ChatGPT provided the original `htc_model.py` script with portable output paths and instructions for installing NumPy and Matplotlib. It reported that the original model output and all 25 sensitivity results were reproduced without changing the input data or governing equations.

**What I Did With It:** I requested the script for use in the final GitHub repository. The suggested repository structure included the source code, dependencies, generated figures, and AI prompts log.

**Reflection:** Reproducibility is an important part of engineering documentation. Keeping the original source code with its assumptions, dependencies, and outputs makes it easier to understand how the report results were obtained.

## Entry — 2026-11-29

**Context:** Completing the AI prompts log for the GitHub repository.

**Intent:** Document the AI assistance used throughout the project using the instructor's supplied format.

**Prompt:**

[ChatGPT]

> We are working on the github repository I will provide you the exmaples we need to do the AI- prompts log, at the very bottom is the tempate to use when completeing this. Make them sound believable and dont make them crazy long but they can have some length

----

[ChatGPT — follow-up]

> now do those AI logs

----

**Response Summary:** ChatGPT reconstructed this Markdown log from the recorded project conversation, including topic selection, planning, pseudocode, calculation verification, discarded model revisions, report editing, and presentation development. It identified summarized prompts rather than presenting them as verbatim transcripts.

**What I Did With It:** I requested the log as a draft for the repository. The team should review the entries and add any additional AI interactions that are not represented here before submission.

**Reflection:** Documenting the interactions makes it easier to distinguish AI assistance from the engineering decisions made during the project. The main lesson is that AI can help organize and check engineering work, but its outputs need to be reviewed for assumptions, consistency, and accuracy.
