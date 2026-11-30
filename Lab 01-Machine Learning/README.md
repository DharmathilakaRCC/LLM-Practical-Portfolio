# Lab 01: Sentiment Analysis Using Traditional Machine Learning

## Laboratory Session

Lab 01 – Sentiment Analysis Using Traditional Machine Learning

## Objective

The objective of this practical was to practise basic Natural Language Processing techniques using a sentiment-analysis dataset. The task was to classify review sentences as either positive or negative using traditional machine-learning methods.

## Dataset

The dataset used was the **Sentiment Labelled Sentences** dataset from the UCI Machine Learning Repository. It contains 3,000 labelled review sentences collected from IMDb, Amazon, and Yelp.

- Label `0` represents negative sentiment.
- Label `1` represents positive sentiment.

Dataset source: [UCI Sentiment Labelled Sentences](https://archive.ics.uci.edu/dataset/331/sentiment%2Blabelled%2Bsentences)

## Tasks and Implementation

The following steps were completed:

1. Downloaded and loaded the IMDb, Amazon, and Yelp review datasets.
2. Combined the three datasets into one DataFrame.
3. Checked the number of sentences and the balance of positive and negative labels.
4. Created a `clean_text` column by:
   - Converting text to lowercase.
   - Removing punctuation and unnecessary characters.
   - Removing extra whitespace.
5. Displayed positive and negative review examples.
6. Found frequently occurring words in positive and negative reviews.
7. Split the dataset into training data (80%) and testing data (20%).
8. Created a Bag-of-Words representation using `CountVectorizer`.
9. Created TF-IDF features using `TfidfVectorizer`.
10. Trained a Logistic Regression model.
11. Evaluated the model using accuracy, precision, recall, F1-score, a classification report, and a confusion matrix.
12. Tested the trained model using new review sentences.

## Results and Evidence

The model was evaluated using 600 test sentences.

| Metric | Result |
|---|---:|
| Accuracy | 82.5% |
| Precision | 81.2% |
| Recall | 84.7% |
| F1-score | 82.9% |

The model performed reasonably well overall. It identified positive reviews slightly more successfully than negative reviews. Positive-review recall was 84.7%, while negative-review recall was 80.3%.

### Screenshots

| Evidence | Screenshot |
|---|---|
| Dataset loading and label counts | ![Dataset loading](<screenshots/L1 ss1.png>) |
| Original and cleaned text | ![Text preprocessing](<screenshots/L1 ss2.png>) |
| Positive and negative review examples | ![Review examples](<screenshots/L1 ss3.png>) |
| Word-frequency charts | ![Word analysis](<screenshots/L1 ss4.png>) |
| Bag-of-Words representation | ![Bag of Words](<screenshots/L1 ss5.png>) |
| Evaluation metrics and classification report | ![Evaluation metrics](<screenshots/L1 ss6.png>) |
| Confusion matrix | ![Confusion matrix](<screenshots/L1 ss7.png>) |
| Predictions for new sentences | ![New predictions](<screenshots/L1 ss8.png>) |

## Observations

Text preprocessing made the review data more consistent by removing punctuation, changing all text to lowercase, and removing unnecessary spaces.

The word-frequency analysis showed that positive and negative reviews use different vocabulary. This helps the model identify patterns associated with each sentiment class.

The Logistic Regression model achieved an accuracy of 82.5%. This means it correctly predicted the sentiment of most test reviews. However, it still made some incorrect predictions. Mixed opinions, short reviews, sarcasm, and unfamiliar words can make sentiment classification more difficult.

## Learning Outcomes

Through this practical, I learned how to:

- Load and combine text datasets using Pandas.
- Clean and preprocess text for machine learning.
- Explore positive and negative sentiment data.
- Create Bag-of-Words and TF-IDF text representations.
- Split data into training and testing sets.
- Train a Logistic Regression classification model.
- Evaluate a model using accuracy, precision, recall, F1-score, and a confusion matrix.
- Make predictions using new sentences.

## Files

- `data/raw/` – Original IMDb, Amazon, and Yelp datasets.
- `notebook/Lab01_Sentiment_Analysis.ipynb` – Complete Jupyter notebook.
- `screenshots/` – Screenshots showing the practical work and results.