
[Access the Images Here](https://drive.google.com/drive/folders/1lXGJcCjQ-rG3Jur7PrGgLM3E09gwuLYh?usp=sharing)

# Sea Urchin Image Dataset for BSUD Detection Research

This repository contains the image dataset compiled for the paper:

> **Image-Based Detection of Bald Sea Urchin Disease: A Review of Visual Phenotypes and Machine Learning Approaches**
> Gurmehar Singh, Harshit Aggarwal, Pooja Gupta\*, Rahul Katarya
> Department of Computer Science and Engineering, Delhi Technological University, New Delhi, India.

---

## About This Dataset

We put this dataset together to support future image-based classification work on Bald Sea Urchin Disease (BSUD). It contains photographs of *Paracentrotus lividus* (Lamarck, 1816) and *Strongylocentrotus purpuratus* (Stimpson, 1857), both species discussed at length in the paper above.

All images were sourced from the **Global Biodiversity Information Facility (GBIF)**, which aggregates occurrence records and media from contributing institutions, research groups, and citizen science platforms around the world. The full collection is available via the Google Drive link referenced in the paper's supplementary materials.

---

## Where the Images Come From

Images were retrieved from the GBIF Occurrence Gallery using the following query URL:

`https://www.gbif.org/occurrence/gallery?q=Paracentrotus%20lividus&taxon_key=2278845&taxon_key=2278852`

We used a Selenium-based script to access the gallery, then manually went through the returned images and selected those that were visually useful — reasonably clear shots where the specimen's body surface, spines, or test were visible enough to be informative for classification purposes.


---

## Please Read Before Using This Data

We want to be upfront about what this dataset is and is not.

**It has not been verified by a domain expert.** No marine biologist or veterinary pathologist reviewed these images, and we do not provide health labels. Images were selected based on the research team's general visual judgment — which is a reasonable starting point, but not a substitute for expert annotation. Anyone looking to use this data for training a classifier should treat it as a raw, unlabelled starting point and arrange their own expert review before assigning disease or health labels.

**Image licensing varies.** Because GBIF draws from many different contributing sources, each image may carry its own licence. We recommend checking the individual record on GBIF before reproducing or redistributing any specific image. The [GBIF Citation Guidelines](https://www.gbif.org/citation-guidelines) are a good place to start.

---

## How to Cite

If this dataset or the accompanying paper is useful to your work, please cite both.

**Paper:**
```
Singh, G., Aggarwal, H., Gupta, P., & Katarya, R. (2025). Image-Based Detection of Bald Sea Urchin
Disease: A Review of Visual Phenotypes and Machine Learning Approaches.
Delhi Technological University.
```

**GBIF Data Source:**
```
GBIF Secretariat (2025). GBIF Occurrence Gallery — Paracentrotus lividus & Strongylocentrotus purpuratus.
https://www.gbif.org/occurrence/gallery?q=Paracentrotus%20lividus&taxon_key=2278845&taxon_key=2278852
Accessed: 2025.
```

If you download occurrence data directly from GBIF for your own research, we recommend using GBIF's formal download mechanism, which generates a citable DOI. See the [GBIF Citation Guidelines](https://www.gbif.org/citation-guidelines) for details.

---

## Drive Structure

```
Sea Urchin Images/
│   ├── Proposed_Healthy/
│   └── Proposed_Diseased/
```

---

## Get in Touch

If you have questions about the dataset or the research, feel free to reach out.

**Pooja Gupta** — poojagupta@dtu.ac.in
Department of Computer Science and Engineering, Delhi Technological University, New Delhi, India.