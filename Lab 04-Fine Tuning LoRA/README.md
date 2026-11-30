# Lab 04: Fine-Tuning an LLM Using QLoRA

## 1. Objective

The objective of this practical was to fine-tune a small instruction-following language model using QLoRA. The fine-tuned model was trained to answer questions about a computer shop.

## 2. GPU Environment

The practical was completed using Google Colab with GPU acceleration.

- **GPU used:** NVIDIA Tesla T4
- **GPU memory:** 14.56 GB

A GPU is useful for LLM fine-tuning because it can perform many calculations simultaneously and provides the memory needed to load and train language models.

## 3. Base Model

The selected model was `Qwen/Qwen2.5-0.5B-Instruct`.

This is a small instruction-tuned causal language model that can run on a GPU using 4-bit quantization.

## 4. Dataset

A custom computer-shop dataset containing 30 question-and-answer pairs was created.

The dataset includes topics such as:

- Laptop specifications
- RAM and storage
- SSD and HDD differences
- Computer performance
- Malware protection
- Laptop maintenance
- Computer accessories
- Warranties and backups

The dataset was split into training data and evaluation data.

## 5. Fine-Tuning Method

QLoRA (Quantized Low-Rank Adaptation) was used for fine-tuning.

The base model was loaded using 4-bit NF4 quantization to reduce GPU memory usage. LoRA adapters were added and trained instead of updating all the parameters of the base model.

### Model Configuration

| Setting | Value |
|---|---|
| Base model | Qwen/Qwen2.5-0.5B-Instruct |
| Fine-tuning method | QLoRA |
| Quantization | 4-bit NF4 |
| LoRA rank | 8 |
| LoRA alpha | 16 |
| LoRA dropout | 0.05 |
| Epochs | 3 |
| Learning rate | 0.0002 |
| Optimizer | Paged AdamW 8-bit |

## 6. Tasks and Implementation

The following tasks were completed during the practical:

1. Installed the required libraries, including Transformers, Datasets, PEFT, TRL, Accelerate and BitsAndBytes.
2. Checked GPU availability, type and memory.
3. Created a 30-question computer-shop dataset.
4. Loaded the Qwen instruction model using 4-bit quantization.
5. Tested the original model using questions that were not included in the training dataset.
6. Configured QLoRA using LoRA adapters.
7. Fine-tuned the model using TRL SFTTrainer.
8. Compared the original and fine-tuned model answers using the same unseen questions.
9. Recorded the fine-tuning loss.
10. Saved the LoRA adapter, dataset, model settings and comparison results.

## 7. Results and Observations

The original base model and the fine-tuned model were evaluated using the same three unseen computer-related questions.

The comparison showed differences in the response style of the two models.

The original base model generally produced longer and more detailed answers. In comparison, the fine-tuned model generated shorter and more direct responses.

For example, when asked how to make a slow laptop faster, the original model provided several general suggestions, while the fine-tuned model suggested upgrading the RAM.

However, the fine-tuned model did not produce better answers in every case. When asked how to protect a laptop from malware, it mainly suggested changing passwords rather than providing direct malware-prevention advice.

### Observations

- The fine-tuned model produced shorter responses.
- The original model provided more detailed general information.
- Fine-tuning changed the response style of the model.
- The fine-tuned model did not consistently provide more accurate or complete answers.
- The small training dataset may have limited the model's ability to generalise to unseen questions.

### Limitations and Possible Improvements

One limitation of this practical was the small dataset size of 30 question-and-answer pairs.

Possible improvements include:

- Increasing the number and variety of training examples.
- Including more detailed and accurate computer-shop information.
- Experimenting with different LoRA configurations.
- Testing additional training epochs.
- Evaluating the model using more unseen questions.
- Using additional evaluation metrics to measure response quality.

Overall, the experiment demonstrated how QLoRA can adapt a language model's response style using a small domain-specific dataset. However, further training and evaluation would be needed to establish whether the fine-tuned model provides consistently better answers.

## 8. Results and Evidence

The following screenshots provide evidence of the implementation and results.

### GPU Environment

![GPU check](<screenshots/L4 ss1.png>)

*Figure 1: GPU availability and NVIDIA Tesla T4 memory check.*

### Dataset Preparation

![Dataset](<screenshots/L4 ss2.png>)

*Figure 2: Computer-shop dataset containing 30 question-and-answer pairs.*

### Original Model Evaluation

![Base model answers](<screenshots/L4 ss3.png>)

*Figure 3: Original base-model answers before fine-tuning.*

### QLoRA Training

![Training](<screenshots/L4 ss4.png>)

*Figure 4: Fine-tuning process and recorded training and validation loss values.*

### Fine-Tuned Model Evaluation

![Fine-tuned output and loss graph](<screenshots/L4 ss5.png>)

*Figure 5: Fine-tuned model output and loss graph.*

### Model Comparison

![Comparison](<screenshots/L4 ss6.png>)

*Figure 6: Comparison of original and fine-tuned model answers.*

### Saved Model Files

![Saved files](<screenshots/L4 ss8.png>)

*Figure 7: Confirmation of saved project files.*

## 9. Learning Outcomes

Through this practical, I learned how to:

- Check GPU availability and memory.
- Select a small instruction-tuned language model.
- Create a domain-specific question-and-answer dataset.
- Use 4-bit NF4 quantization.
- Configure LoRA adapters using PEFT.
- Fine-tune a language model using TRL SFTTrainer.
- Compare a base model with a fine-tuned model.
- Evaluate model responses using unseen questions.
- Save a LoRA adapter and fine-tuning results.

## 10. Conclusion

This practical provided hands-on experience in fine-tuning a small language model using QLoRA. It demonstrated how quantization and LoRA adapters can reduce the computational requirements of fine-tuning.

The comparison between the original and fine-tuned models helped demonstrate the effect of domain-specific training on model responses. The practical also highlighted the importance of dataset quality, evaluation and further experimentation when developing fine-tuned language models.

## 11. Project Files

```text
Lab 04-Fine Tuning LoRA/
│
├── adapter-model_lora_adapter/
│   ├── adapter_config.json
│   ├── adapter_model.safetensors
│   ├── chat_template.jinja
│   ├── README.md
│   ├── tokenizer_config.json
│   ├── tokenizer.json
│   └── training_args.bin
│
├── dataset/
│   └── dataset.json
│
├── notebook/
│   └── Lab04_QLoRA_Fine_Tuning.ipynb
│
├── results/
│   ├── comparison_results.json
│   └── model_settings.json
│
├── screenshots/
│   ├── L4 ss1.png
│   ├── L4 ss2.png
│   ├── L4 ss3.png
│   ├── L4 ss4.png
│   ├── L4 ss5.png
│   ├── L4 ss6.png
│   └── L4 ss8.png
│
└── README.md
```

