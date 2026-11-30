# Lab 03: Developing a Tiny Transformer Language Model

## Laboratory Session

Lab 03 – Developing a Tiny Transformer Language Model

## Objective

The objective of this practical was to develop a small Transformer language model that predicts the next character in a story. The model was trained using a small subset of the TinyStories dataset and then used to generate text.

## Dataset

The `roneneldan/TinyStories` dataset was loaded from Hugging Face.

A subset of 200 stories was used to make the experiment manageable on a normal computer.

Dataset source: [TinyStories on Hugging Face](https://huggingface.co/datasets/roneneldan/TinyStories)

## Tasks and Implementation

The following tasks were completed:

1. Loaded and explored 200 TinyStories examples.
2. Displayed sample stories and created a graph showing story-length distribution.
3. Split the data into 80% training and 20% validation.
4. Used character-level tokenisation.
5. Created input and target sequences for next-character prediction.
6. Built a decoder-only Tiny Transformer model using PyTorch.
7. Used token embeddings and positional embeddings.
8. Implemented masked multi-head self-attention.
9. Added feed-forward layers, residual connections and layer normalization.
10. Trained the model using cross-entropy loss and the AdamW optimizer.
11. Recorded training and validation loss across five epochs.
12. Calculated validation loss and perplexity.
13. Generated text using the prompt `Once upon a time`.
14. Compared a two-layer model with a one-layer experiment.
15. Saved the model parameters, configurations and generated text.

## Model Configuration

| Setting | Original Model | One-Layer Experiment |
|---|---:|---:|
| Tokenisation | Character-level | Character-level |
| Context length | 64 | 64 |
| Embedding dimension | 96 | 96 |
| Attention heads | 4 | 4 |
| Transformer layers | 2 | 1 |
| Dropout | 0.1 | 0.1 |
| Epochs | 5 | 5 |
| Optimizer | AdamW | AdamW |
| Learning rate | 0.0003 | 0.0003 |

## Original Experiment Results

The following results were recorded in the original experiment configuration files.

| Metric | Original Model (2 layers) | One-Layer Experiment |
|---|---:|---:|
| Validation loss | 2.3547 | 2.4087 |
| Perplexity | 10.54 | 11.12 |

The original two-layer model achieved lower validation loss and perplexity than the one-layer experiment.

## Reconstructed Notebook Results

The original notebook file was found to be empty. Therefore, a reconstructed notebook was created using the available practical instructions, project files and recorded experiment information.

The reconstructed notebook was executed successfully.

| Metric | Reconstructed 2-Layer Model |
|---|---:|
| Training epochs | 5 |
| Final validation loss | Approximately 2.33 |
| Perplexity | 10.2776 |

The training and validation losses decreased during the reconstructed training process. The generated text was not always meaningful, showing that the model still needs more training and data to produce better stories.

These results belong to the reconstructed training run and are separate from the original experiment results.

## Generated-Text Observations

The model was tested using the prompt `Once upon a time`.

The reconstructed model successfully generated text, but some of the output was not meaningful. This may be due to the small dataset and limited training iterations.

## Performance Improvements

The model performance could be improved by:

- Training with more TinyStories examples.
- Increasing the number of training epochs.
- Increasing the embedding dimension.
- Experimenting with different numbers of Transformer layers and attention heads.
- Adjusting the learning rate and dropout.
- Using token or subword tokenisation.
- Training on a GPU for longer training runs.

## Results and Evidence

The following screenshots show the implementation and experimental results.

| Evidence | Screenshot |
|---|---|
| TinyStories samples and dataset statistics | ![Dataset samples](<screenshots/L3 ss1.png>) |
| TinyStories text-length distribution | ![Text-length graph](<screenshots/L3 ss2.png>) |
| Vocabulary and character-level tokenisation | ![Tokenisation](<screenshots/L3 ss3.png>) |
| Input and target sequences | ![Training sequences](<screenshots/L3 ss4.png>) |
| Transformer configuration and model parameters | ![Model architecture](<screenshots/L3 ss5.png>) |
| Training and validation loss graph | ![Loss graph](<screenshots/L3 ss6.png>) |
| Original model evaluation | ![Original evaluation](<screenshots/L3 ss7.png>) |
| Original generated text | ![Original generation](<screenshots/L3 ss8.png>) |
| Model comparison and experiment results | ![Experiment comparison](<screenshots/L3 ss9.png>) |
| Saved model and result files | ![Saved files](<screenshots/L3 ss10.png>) |

## Learning Outcomes

Through this practical, I learned how to:

- Load and explore text data from Hugging Face.
- Convert text into numerical values using character-level tokenisation.
- Prepare sequences for next-character prediction.
- Build a Transformer model using PyTorch.
- Understand masked self-attention.
- Train and evaluate a language model.
- Calculate validation loss and perplexity.
- Generate text using a trained model.
- Compare different model settings.

## Conclusion

This practical helped me understand how a small Transformer language model works. I gained experience in preparing text data, building the model, training it and evaluating its performance. I also learned how changing the model settings can affect the results.

## Files

- `notebook/Lab03_Tiny_Transformer.ipynb` – Reconstructed practical notebook.
- `models/original_tiny_transformer.pt` – Original two-layer model.
- `models/original_model_config.json` – Original model configuration.
- `models/one_layer_experiment_model.pt` – One-layer experiment model.
- `models/one_layer_experiment_config.json` – One-layer experiment configuration.
- `models/reconstructed_2layer_model.pt` – Model saved from the reconstructed training run.
- `models/reconstructed_2layer_config.json` – Reconstructed model configuration and training results.
- `results/generated_stories.txt` – Original generated story outputs.
- `results/reconstructed_generated_story.txt` – Generated text from the reconstructed model.
- `screenshots/` – Screenshots of the implementation and results.