# Lab 03: Developing a Tiny Transformer Language Model

## Objective

The objective of this practical was to develop a small Transformer language model that predicts the next character in a story. The model was trained using a small subset of the TinyStories dataset and then used to generate short story continuations.

## Dataset

The `roneneldan/TinyStories` dataset was loaded from Hugging Face.

A subset of 200 stories was used so that the model could be trained on a normal computer in a reasonable time.

Dataset source: [TinyStories on Hugging Face](https://huggingface.co/datasets/roneneldan/TinyStories)

## Tasks and implementation

The following tasks were completed:

1. Loaded and explored 200 TinyStories examples.
2. Displayed story samples and created a graph showing story-length distribution.
3. Split the stories into 80% training data and 20% validation data.
4. Used character-level tokenization.
5. Created input and target sequences for next-character prediction.
6. Built a decoder-only Tiny Transformer model.
7. Used token embeddings and positional embeddings.
8. Used masked multi-head self-attention.
9. Used feed-forward layers, residual connections, and layer normalization.
10. Trained the model using cross-entropy loss and the AdamW optimizer.
11. Recorded training and validation loss across five epochs.
12. Calculated validation loss and perplexity.
13. Generated story text using prompts such as `Once upon a time`.
14. Compared the original two-layer model with a one-layer experiment model.
15. Saved trained models, configurations, and generated stories.

## Model configuration

| Setting | Original model | Experiment model |
| --- | ---: | ---: |
| Tokenization | Character-level | Character-level |
| Context length | 64 characters | 64 characters |
| Embedding dimension | 96 | 96 |
| Attention heads | 4 | 4 |
| Transformer layers | 2 | 1 |
| Dropout | 0.1 | 0.1 |
| Epochs | 5 | 5 |
| Optimizer | AdamW | AdamW |
| Learning rate | 0.0003 | 0.0003 |

## Results

| Metric | Original model: 2 layers | Experiment model: 1 layer |
| --- | ---: | ---: |
| Final validation loss | 2.3547 | 2.4087 |
| Validation perplexity | 10.54 | 11.12 |

The original two-layer model achieved a lower validation loss and lower perplexity than the one-layer model. Lower values are better, so the original model performed better at predicting the next character.

## Generated-text observations

The trained model generated text after the prompt `Once upon a time`.

The generated text contains some character and word-like patterns, but it is not yet a clear story. This is expected because the model was trained using only 200 stories for five epochs and uses character-level tokenization.

The one-layer experiment model produced weaker text than the original two-layer model. This supports the validation-loss results: the two-layer model learned more useful patterns from the training data.

## Performance improvements

The model performance could be improved by:

- training with more TinyStories examples;
- increasing the number of training epochs;
- increasing the embedding dimension;
- using more Transformer layers or attention heads;
- tuning the learning rate and dropout value;
- using token or subword tokenization instead of character-level tokenization;
- training on a GPU for longer training runs.

## Evidence

| Evidence | Screenshot |
| --- | --- |
| TinyStories samples and dataset statistics | ![Dataset samples](<screenshots/L3 ss1.png>) |
| TinyStories text-length distribution | ![Text-length graph](<screenshots/L3 ss2.png>) |
| Vocabulary size and character-level tokenization | ![Tokenization](<screenshots/L3 ss3.png>) |
| Input and target sequences for next-character prediction | ![Training sequences](<screenshots/L3 ss4.png>) |
| Transformer architecture and parameter count | ![Model architecture](<screenshots/L3 ss5.png>) |
| Training and validation loss graph | ![Loss graph](<screenshots/L3 ss6.png>) |
| Original model validation loss and perplexity | ![Original evaluation](<screenshots/L3 ss7.png>) |
| Generated text from the original two-layer model | ![Original generation](<screenshots/L3 ss8.png>) |
| Two-layer versus one-layer comparison and experiment output | ![Experiment comparison](<screenshots/L3 ss9.png>) |
| Confirmation that models and results were saved | ![Saved files](<screenshots/L3 ss10.png>) |

## Learning outcomes

Through this practical, I learned how to:

- load text data from Hugging Face;
- tokenize text at character level;
- prepare sequences for next-token prediction;
- build a small Transformer architecture using PyTorch;
- use masked self-attention for language modelling;
- train and validate a language model;
- calculate validation loss and perplexity;
- generate text from a trained language model;
- compare model settings and explain their effect on performance.

## Files

- `notebook/Lab03_Tiny_Transformer.ipynb` - complete notebook
- `models/` - saved model files and configuration files
- `results/` - generated stories and comparison results
- `screenshots/` - screenshots of the implementation and results