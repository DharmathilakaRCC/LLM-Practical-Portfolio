# Lab 04: Fine-Tuning an LLM Using QLoRA

## Objective

The objective of this practical was to fine-tune a small instruction-following language model using QLoRA. The fine-tuned model was trained to answer questions about a computer shop.

## GPU environment

The practical was completed using Google Colab with a GPU.

GPU used: [Add GPU name and memory from your screenshot]

A GPU is useful for LLM fine-tuning because it can perform many calculations at the same time and provides the memory needed to load and train language models.

## Base model

The selected model was `Qwen/Qwen2.5-0.5B-Instruct`.

This is a small instruction-tuned causal language model that can run on a GPU using 4-bit quantization.

## Dataset

A custom computer-shop dataset containing 30 question-and-answer pairs was created.

The dataset includes topics such as:

- laptop specifications;
- RAM and storage;
- SSD and HDD differences;
- computer performance;
- malware protection;
- laptop maintenance;
- computer accessories;
- warranties and backups.

The dataset was split into training data and evaluation data.

## Fine-tuning method

QLoRA was used for fine-tuning.

The base model was loaded using 4-bit NF4 quantization to reduce GPU memory usage. LoRA adapters were added and trained instead of training all base-model parameters.

| Setting | Value |
| --- | --- |
| Base model | Qwen/Qwen2.5-0.5B-Instruct |
| Fine-tuning method | QLoRA |
| Quantization | 4-bit NF4 |
| LoRA rank | 8 |
| LoRA alpha | 16 |
| LoRA dropout | 0.05 |
| Epochs | 3 |
| Learning rate | 0.0002 |
| Optimizer | Paged AdamW 8-bit |

## Tasks and implementation

The following tasks were completed:

1. Installed Transformers, Datasets, PEFT, TRL, Accelerate, and BitsAndBytes.
2. Checked GPU availability, type, and memory.
3. Created a 30-question computer-shop dataset.
4. Loaded the Qwen instruction model using 4-bit quantization.
5. Tested the original model using unseen questions.
6. Configured QLoRA using LoRA adapters.
7. Fine-tuned the model using TRL SFTTrainer.
8. Compared original and fine-tuned model answers using the same unseen questions.
9. Recorded the fine-tuning loss.
10. Saved the LoRA adapter, dataset, model settings, and comparison results.

## Results and observations

The original model produced general answers to computer-shop questions.

After fine-tuning, the model produced answers that were more focused on the computer-shop domain and the question-answer style used in the training data.

The model was tested using questions that were not included in the 30 training pairs. This helped compare how the original and fine-tuned models responded to unseen questions.

One limitation is that the dataset was small. More question-answer pairs, more training epochs, and further parameter tuning could improve the fine-tuned model.

## Evidence

| Evidence | Screenshot |
| --- | --- |
| GPU check: Tesla T4 with 14.56 GB memory | ![GPU check](<screenshots/L4 ss1.png>) |
| Computer-shop dataset: 30 question-answer pairs | ![Dataset](<screenshots/L4 ss2.png>) |
| Original base-model answers before fine-tuning | ![Base model answers](<screenshots/L4 ss3.png>) |
| QLoRA training completed: training and validation loss values | ![Training](<screenshots/L4 ss4.png>) |
| Fine-tuned-model output and QLoRA loss graph | ![Fine-tuned output and loss graph](<screenshots/L4 ss5.png>) |
| Direct comparison: base-model versus fine-tuned-model answers | ![Comparison](<screenshots/L4 ss6.png>) |
| Confirmation that Lab 04 files were saved | ![Saved files](<screenshots/L4 ss8.png>) |

## Learning outcomes

Through this practical, I learned how to:

- check GPU availability and memory;
- select a small instruction-tuned LLM;
- create a domain-specific question-and-answer dataset;
- use 4-bit NF4 quantization;
- configure LoRA adapters with PEFT;
- fine-tune a model using TRL SFTTrainer;
- compare a base model with a fine-tuned model;
- save a LoRA adapter and fine-tuning results.

## Files

- `notebook/Lab04_QLoRA_Fine_Tuning.ipynb` - Colab notebook
- `dataset/` - computer-shop question-and-answer dataset
- `results/` - model comparison and settings files
- `adapter-model/` - saved LoRA adapter
- `screenshots/` - implementation and output evidence