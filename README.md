
# AI Compute Platforms, Applications & Trends

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Apache Spark](https://img.shields.io/badge/Apache_Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![Apache Kafka](https://img.shields.io/badge/Apache_Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Jenkins](https://img.shields.io/badge/Jenkins-D24939?style=for-the-badge&logo=jenkins&logoColor=white)

## Overview

This repository contains classroom practicals, lab assignments,
implementation exercises, and hands-on experiments for the
**AI Compute Platforms, Applications & Trends** module of the
**Post Graduate Certificate Programme in Artificial Intelligence
(PGCP-AI), C-DAC**.

The module focuses on distributed computing, large-scale data
processing, machine learning deployment, containerization,
DevOps, CI/CD pipelines, and cloud computing for AI/ML applications.

## Module Details

| Parameter | Details |
|---|---|
| Programme | PGCP-AI |
| Module | AI Compute Platforms, Applications & Trends |
| Batch | August 2026 |
| Total Duration | 180 Hours |
| Theory | 60 Hours |
| Laboratory | 60 Hours |
| Self-Learning | 60 Hours |
| Total Sessions | 26 |

## Syllabus

### Part I — PySpark and Distributed Computing

| Sessions | Topics |
|---|---|
| 1–2 | Apache Spark, Hadoop Streaming, RDDs, SparkContext, SparkSession, DataFrames |
| 3–4 | Exploratory Data Analysis and ETL using PySpark |
| 5 | Apache Kafka and Spark Streaming |
| 6 | Kafka Producers, Consumers and Kafka Connect |
| 7 | Machine Learning using Spark MLlib |
| 8 | Deep Learning using Spark and FastAPI Model Deployment |
| 9 | Spark SQL |
| 10 | Database Integration and Workflow Execution |

### Part II — DevOps for AI/ML

| Sessions | Topics |
|---|---|
| 11–12 | Version Control, Git and GitHub |
| 13–14 | Docker, Containers, Images and Networking |
| 15–16 | Kubernetes, Pods, Deployments and Services |
| 17–18 | Continuous Integration and Deployment using Jenkins |
| 19–20 | Cloud Computing Fundamentals and Cloud Providers |
| 21–22 | SaaS, PaaS, IaaS and Cloud Monitoring |
| 23–24 | Cloud Deployment, Pricing and Compute Services |
| 25–26 | Cloud Computing Platforms for AI/ML |

## Repository Structure

```text
pgcp-ops/
├── DAY1/
│   ├── data.txt
│   ├── ex01.py
│   ├── ex02.py
│   ├── ex03_mapper.py
│   ├── ex03_reducer.py
│   ├── ex04.py
│   ├── ex05.py
│   └── ex06.py
├── DAY4/
│   ├── ex1/
│   │   ├── .env.example
│   │   └── docker-compose.yaml
│   └── ex2/
│       ├── Dockerfile
│       ├── docker-compose.yaml
│       └── src/
│           └── index.html
├── .gitignore
├── requirements.txt
└── README.md
```

The repository is organized into day-wise directories.
Additional practicals, datasets, assignments, configuration
files and deployment scripts will be added as the module progresses.

## Practical Progress

| Day | Topics | Directory |
|---|---|---|
| Day 01 | Python word count, MapReduce, Spark, RDDs, lazy evaluation, map, flatMap and reduceByKey | [DAY1](./DAY1/) |
| Day 02 | Pending classroom practicals | — |
| Day 03 | Pending classroom practicals | — |
| Day 04 | Docker Compose, WordPress, MySQL, phpMyAdmin and Nginx static website | [DAY4](./DAY4/) |

## Technologies and Tools

### Programming and Data Processing

- Python
- SQL
- Apache Hadoop
- Apache Spark
- PySpark
- Spark SQL
- Apache Kafka

### Machine Learning and Model Serving

- Spark MLlib
- Deep Learning
- FastAPI
- REST APIs

### DevOps and Infrastructure

- Git and GitHub
- Docker
- Kubernetes
- Jenkins
- Linux
- Bash

### Cloud Computing

- Amazon Web Services (AWS)
- Microsoft Azure
- Google Cloud Platform (GCP)

## Environment Setup

### Prerequisites

- Python
- Java Development Kit (compatible with the installed Spark version)
- Git
- Python package manager (pip)

Docker, Kubernetes, Kafka and Jenkins will be configured
as their respective practical sessions progress.

### Create a Virtual Environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### Install Python Dependencies

Install dependencies as required by individual practicals.

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Run a Practical

```bash
python DAY1/ex01.py
python DAY1/ex04.py
python DAY1/ex05.py
python DAY1/ex06.py
```

### Run the MapReduce Word Count

From the repository root, using a shell with the `sort` command:

```bash
python DAY1/ex03_mapper.py < DAY1/data.txt | sort | python DAY1/ex03_reducer.py
```

The mapper emits word/count pairs; sorting groups equal words before the reducer.

### Day 4: Docker Compose

Install Docker with the Compose plugin before running these exercises.

**Exercise 1 — WordPress, MySQL and phpMyAdmin**

```bash
cd DAY4/ex1
cp .env.example .env
```

Edit `.env` to choose unique local passwords, then run:

```bash
docker compose up -d
docker compose ps
```

- WordPress: http://localhost:8000
- phpMyAdmin: http://localhost:8080

Stop the services with `docker compose down`. Existing MySQL volumes retain
their original database credentials; changing the environment variables does
not update an initialized database. If reusing an existing installation,
coordinate credential changes with MySQL and WordPress; do not remove volumes
unless you intend to delete the stored data.

**Exercise 2 — Nginx static website**

From the repository root:

```bash
cd DAY4/ex2
docker compose up -d --build
```

Open http://localhost:8888. Stop the container with `docker compose down`.

## Learning Objectives

- Understand distributed computing and parallel data processing.
- Implement MapReduce and PySpark applications.
- Perform large-scale data analysis and ETL operations.
- Build real-time data processing pipelines using Kafka and Spark.
- Develop machine learning pipelines using Spark MLlib.
- Expose trained machine learning models through FastAPI.
- Containerize applications using Docker.
- Deploy and orchestrate applications using Kubernetes.
- Automate software delivery using CI/CD pipelines.
- Explore cloud infrastructure and AI/ML services.

## Evaluation Pattern

| Component | Weightage |
|---|---:|
| Theory Examination | 40% |
| Laboratory Examination | 40% |
| Internal Assessment | 20% |
| Total | 100% |
