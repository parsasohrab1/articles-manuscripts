# What Share of Field Values Stated by a Language Model Match the NTSB Record? A Sample of Public Occurrence Narratives

What Share of Field Values Stated by a Language Model Match the NTSB Record? A Sample of Public Occurrence Narratives

Mohammad Parsa Sohrabi · Parsa International Group, Istanbul, Türkiye · Petro Pala Toos · oil.ms.sohrabi@gmail.com

Abstract

Language models can summarise an aviation occurrence and still state a fact the source narrative does not support. This study measured that risk on public records rather than on invented claims. One language model (Qwen/Qwen2.5-0.5B-Instruct) read a random sample of 200 narratives from the NTSB pre-2008 aviation database (27443 records, 1974–2007) and was asked to state four values: highest injury, basic weather, light, and whether the event was a mid-air collision. It was instructed to answer unknown when the narrative did not say. Each answer was compared with the structured field stored for the same event. Of 800 field slots, the model gave a code for 669 and abstained on 131. Among the codes it gave, 350 matched the structured field (52.3%) and 319 did not. Matched rates by field, among answered claims, were 58.4% for injury, 79.7% for weather, 84.1% for light and 6.1% for mid-air. On a held-out part of the sample, a separate text classifier trained only on other narratives assigned a support score to each stated code. For midair, 0.0% of 37 mismatched held-out claims were above the cutoff, and 100.0% of 3 matched claims were. The language model saw only the sample, so these rates are not a performance figure for the full database. No investigator reviewed the statements. Nothing here is a basis for accepting a summary in an investigation, and the calibration rule that turns a support score into a cutoff is not described in this abstract.

Keywords: aviation safety; large language models; accident narratives; claim check; NTSB

The study is summarised in the graphical abstract (Figure 1).

Figure 1. Graphical abstract: data, method and main finding.

Image specification: figures/fig1.png; graphical abstract; 1340 x 459 px; 170 x 58 mm at 200 dpi; PNG (indexed colour); 14 KB; source: manuscript abstract.

1. Introduction

Language models can summarise an aviation occurrence and still state a fact that the source narrative does not support (Ji et al., 2023). Checking every statement by hand is impractical, so the first question is how often statements of a given kind are wrong. This study measures that rate on public records rather than on invented claims: a language model reads a random sample of occurrence narratives and states four field values, which are compared with the structured fields stored for the same events. We then ask whether a support score trained on other narratives separates matching from mismatching statements. We use a small open model and a small sample, so the rates describe this sample and not the full database or other models.

2. Data and model

Data. The NTSB pre-2008 aviation accident and incident database holds 27,443 records from 1974 to 2007. A random sample of 200 narratives was drawn with seed 0. Narratives were truncated to 3000 characters (66 of 200 were truncated). The structured fields used for comparison are highest injury, basic weather, light condition and whether the event was a mid-air collision.

Model. One language model, Qwen/Qwen2.5-0.5B-Instruct (Qwen Team, 2024), was asked for each narrative to state the four values and was instructed to answer unknown when the narrative did not say. Its answers were mapped to the field codes. No investigator reviewed the statements, and the structured field is taken as the reference although it may itself contain errors.

3. Method

A statement is a slot (one narrative, one field): 800 slots. An answer that gives a code is compared with the structured field and counted as a match or a mismatch; an unknown answer is counted as an abstention. The match rate is computed among answered slots. For the support analysis, a text classifier trained only on other narratives assigns a support score to each stated code; claims are split into 120 for training, 40 for calibration and 40 for testing. A field is evaluated only when the calibration claims contain at least 20 mismatches. The rule that turns a support score into a cutoff is not described in this paper.

The processing steps are shown in Figure 2.

Figure 2. Processing steps of the study.

Image specification: figures/fig2.png; flowchart; 1340 x 640 px; 170 x 81 mm at 200 dpi; PNG (indexed colour); 16 KB; source: manuscript method text.

The evaluation design is shown in Figure 3.

Figure 3. Evaluation design: what is compared and what is measured.

Image specification: figures/fig3.png; design diagram; 1340 x 600 px; 170 x 76 mm at 200 dpi; PNG (indexed colour); 12 KB; source: manuscript method text.

4. Results

Of 800 slots, the model gave a code for 669 and abstained on 131. Among the answered slots, 350 matched the structured field (52.3%) and 319 did not (Table 1). The match rate depended on the field: 58.4% for injury, 79.7% for weather, 84.1% for light and 6.1% for mid-air collision. For light, the model abstained on 112 of 200 narratives, so the 84.1% concerns only the 88 answered slots. For mid-air, the model answered 197 slots and was right on 12.

Table 1. Field values stated by the model compared with the NTSB structured fields (200 narratives).

Match rate among answered claims is shown in Figure 4.

Figure 4. Match rate among answered claims

Image specification: figures/fig4.png; bar chart; 1340 x 580 px; 170 x 74 mm at 200 dpi; PNG (indexed colour); 8 KB; source: manuscript Table 1.

Answered and abstained slots is shown in Figure 5.

Figure 5. Answered and abstained slots

Image specification: figures/fig5.png; bar chart; 1340 x 580 px; 170 x 74 mm at 200 dpi; PNG (indexed colour); 9 KB; source: manuscript Table 1.

Matches and mismatches is shown in Figure 6.

Figure 6. Matches and mismatches

Image specification: figures/fig6.png; bar chart; 1340 x 580 px; 170 x 74 mm at 200 dpi; PNG (indexed colour); 10 KB; source: manuscript Table 1.

Support score. A cutoff could be estimated for only one field. For injury (16 mismatches in calibration), weather (8) and light (2) there were fewer than 20 mismatched calibration claims, so no cutoff was estimated. For mid-air, 0.0% of the 37 mismatched claims in the held-out part were above the cutoff and 100.0% of the 3 matched claims were. The three matched claims are too few to say how often true claims would be accepted, and the mid-air result concerns a field in which almost all statements are wrong.

5. Discussion and limitations

More than half of the field values stated by a small model matched the record, but the rate ranges from 6.1% to 84.1% by field, and the model's statements on mid-air collisions are almost always wrong. The sample is 200 narratives, one small model and four fields, so the rates are not a performance figure for the full database or for larger models. The structured field is not an independent ground truth, the support analysis could be completed for one field only, and no investigator reviewed the statements. Nothing here is a basis for accepting a summary in an investigation.

Figure 7 marks the limits of the evidence.

Figure 7. Scope of the evidence.

Image specification: figures/fig7.png; scope diagram; 1340 x 450 px; 170 x 57 mm at 200 dpi; PNG (indexed colour); 12 KB; source: manuscript limitations.

6. Conclusion

On a sample of 200 public NTSB narratives, a small language model stated field values that matched the structured record in 52.3% of answered slots, with large differences between fields. A support score separated true from false claims for one field only. Rates of this kind should be measured for any model before its aviation summaries are trusted.

Implementation and reproducibility

The study is the repository articles-avguard-grounding, branch feat/avguard-grounding-realdata: src/avguard (llm_audit.py, conformal.py, verifier.py, record.py) and scripts/run_experiment.py, which writes every number in this paper to outputs/results.json together with the SHA-256 of the sample and the model responses. No API key is stored in the repository. Unit tests (10) use synthetic fixtures and are not used for any reported result.

Data and code availability

The NTSB data are public. The code and result files are in the author's repository [visibility to be confirmed before submission] and are available on request.

Declarations

Author contributions: the author designed the study, wrote the code, ran the experiments, analysed the results and wrote the manuscript.

The author received no specific external funding for this work.

Competing interests: The author is the founder and chief executive of Petro Pala Toos, which develops industrial AI products and has filed patent applications in related application areas. No claim of those applications is disclosed, implemented or evaluated in this paper; all methods used here are standard published components.

References

Ji, Z. et al. (2023) Survey of hallucination in natural language generation. ACM Computing Surveys, 55(12), 248.

Qwen Team (2024) Qwen2.5 technical report. arXiv:2412.15115.

National Transportation Safety Board. Aviation accident database and synopses, 1974–2007 (pre-2008 database). https://www.ntsb.gov/.
