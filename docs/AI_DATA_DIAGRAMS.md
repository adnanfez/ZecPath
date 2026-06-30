# AI Data Diagrams

This document contains Task 7 diagrams for ZecPath and is designed to complement existing implementation and documentation.

## 1) AI Data Pipeline

```mermaid
graph LR
    A[Resume Upload] --> B[Resume Parser Service]
    B --> C[Parsed Candidate Profile]

    D[Job Description Input] --> E[JD Parser ATS Service]
    E --> F[Structured Job Profile]

    C --> G[ATS AI Service]
    F --> G
    G --> H[ATS Score and Match Report]

    H --> I[Screening AI Service]
    C --> I
    F --> I
    I --> J[Screening Report]

    J --> K[Interview Intelligence Service]
    C --> K
    F --> K
    K --> L[Interview Transcript and Evaluation]

    L --> M[Behavior Analysis Service]
    M --> N[Behavior Report]

    H --> O[Decision and Scoring Service]
    J --> O
    L --> O
    N --> O
    O --> P[Final Hiring Decision]
    P --> Q[Offer Record]

    P --> R[Archive and Compliance Store]
    Q --> R
    C --> R
    F --> R

    R --> S[Training Dataset Builder]
    S --> T[Feature and Label Datasets]
    T --> U[Model Registry and Experiment Tracking]
    U --> V[Model Deployment]
    V --> G
    V --> I
    V --> K
    V --> M
    V --> O
```

## 2) AI Data Lifecycle

```mermaid
graph TD
    A[Resume Uploaded Raw Artifact] --> B[Parse Resume to Structured Profile]
    B --> C[Score with ATS AI]
    C --> D[Generate Screening Report]
    D --> E[Run Interview Intelligence]
    E --> F[Capture Transcript and Evaluation]
    F --> G[Run Behavior Analysis]
    G --> H[Aggregate in Decision and Scoring]
    H --> I[Create Final Hiring Decision]
    I --> J[Generate Offer or Rejection Record]
    J --> K[Archive Immutable Decision Snapshot]
    K --> L[Build Curated Training Dataset]
    L --> M[Validate and Label Dataset]
    M --> N[Retrain and Register New Model Version]
    N --> O[Deploy New Version with Rollback Guardrails]
    O --> C

    I --> P[Human Recruiter Feedback]
    J --> Q[Candidate Outcome Signals]
    P --> L
    Q --> L
```

## 3) Storage Architecture

```mermaid
graph TB
    subgraph Raw_Zone
        R1[raw resumes object store]
        R2[raw jds object store]
        R3[interview audio and transcript inputs]
    end

    subgraph Processed_Zone
        P1[parsed candidate profiles json]
        P2[normalized job profiles json]
        P3[ats scoring outputs]
        P4[screening reports]
        P5[interview evaluations]
        P6[behavior analysis reports]
    end

    subgraph Decision_Zone
        D1[decision scorecards]
        D2[final hiring decisions]
        D3[offer records]
    end

    subgraph Governance_and_Metadata
        G1[metadata index candidate_id application_id job_id]
        G2[model registry and versions]
        G3[audit and lineage logs]
    end

    subgraph ML_Training_Zone
        M1[curated training datasets]
        M2[dataset versions and manifests]
        M3[experiment metrics and artifacts]
    end

    subgraph Archive_Zone
        A1[immutable archive storage]
        A2[retention and compliance snapshots]
    end

    R1 --> P1
    R2 --> P2
    R3 --> P5

    P1 --> P3
    P2 --> P3
    P1 --> P4
    P2 --> P4
    P5 --> P6

    P3 --> D1
    P4 --> D1
    P5 --> D1
    P6 --> D1
    D1 --> D2
    D2 --> D3

    P1 --> G1
    P2 --> G1
    P3 --> G1
    P4 --> G1
    P5 --> G1
    P6 --> G1
    D2 --> G3
    D3 --> G3

    P1 --> M1
    P2 --> M1
    D2 --> M1
    D3 --> M1
    M1 --> M2
    M2 --> M3
    M3 --> G2

    D2 --> A1
    D3 --> A1
    G3 --> A2
    A1 --> A2
```
