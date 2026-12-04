# ExplainGuard (new product) -> Current Medical Imaging, special issue on explainable foundation models (deadline 2027-07-16) — draft abstract and checklist
Repo: repos/explainguard (local; 4 tests pass). NOTE: no foundation model was evaluated.
## Draft title
Are Gradient Saliency Maps Faithful in Chest X-Ray Classifiers? A Deletion-Insertion Audit on PneumoniaMNIST
## Draft abstract
Saliency maps are widely shown beside medical image predictions, but their faithfulness is rarely measured. We audit gradient, gradient-times-input and occlusion maps of a small CNN on PneumoniaMNIST (64x64 chest X-rays; test AUROC 0.953) using deletion and insertion AUC with a blurred baseline, a random-map reference and bootstrap confidence intervals over 120 correctly classified images. Gradient and gradient-times-input maps were less faithful than random maps (deletion AUC 0.979 and 0.978 vs 0.956; insertion 0.911 and 0.915 vs 0.957), whereas occlusion was more faithful (0.899; 0.986) and more stable under noise (rank correlation 0.80 vs 0.50). Because occlusion uses the same perturbation as the metric, it is favoured by construction. [Medical foundation models, pixel-level ground truth: to be measured.]
## Checklist
- [ ] Current Medical Imaging special-issue page: topic fit (explainable foundation models), deadline 2027-07-16, APC; add at least one pretrained medical encoder (needs weights and likely a GPU — not available here)
- [ ] Add pixel-level ground truth (e.g. RSNA pneumonia boxes) to assess localisation; more models and seeds
- [ ] Cite RISE, Poly-CAM, arXiv 2006.00063 and the VinDr-CXR faithfulness benchmark; attorney check; authors/COI/code link; submission by the user
