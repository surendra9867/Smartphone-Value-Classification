# SmartSpec – Viva Questions and Short Answers

1. **What is SmartSpec?**  
   SmartSpec is an ML classification project that predicts a smartphone's price category from its specifications.

2. **What type of machine learning is used?**  
   Supervised learning, because the training data has price-based category labels.

3. **Is this classification or regression?**  
   Classification, because the output is one of four categories.

4. **What are the four categories?**  
   Budget, Mid-range, Upper-mid-range, and Premium.

5. **What is the dataset source?**  
   An Indian smartphone specifications dataset from the source repository linked in the README.

6. **What is data cleaning?**  
   Finding and correcting invalid, missing, duplicate, or inconsistent data.

7. **What is feature engineering?**  
   Preparing useful input variables and creating the target label from the phone's price.

8. **Which algorithms are compared?**  
   Logistic Regression, Decision Tree, and Random Forest.

9. **Why compare multiple algorithms?**  
   To identify which one performs best on the same test split and metrics.

10. **What is a confusion matrix?**  
    A table that compares actual classes with predicted classes.

11. **What is accuracy?**  
    The proportion of all test predictions that are correct.

12. **What is precision?**  
    Of the records predicted as a class, how many truly belong to that class.

13. **What is recall?**  
    Of the records that truly belong to a class, how many the model finds.

14. **What is F1-score?**  
    A combined measure of precision and recall.

15. **What is overfitting?**  
    When a model learns training data too closely and performs poorly on new data.

16. **What is target leakage in this project?**  
    It would happen if the actual price were included as an input when price is also used to create the target category. SmartSpec excludes price from model inputs.

17. **Why use a train/test split?**  
    To evaluate the model on records it did not train on.

18. **Why use Streamlit?**  
    It provides a simple web interface for entering phone specifications and seeing a prediction.

19. **Does the model predict the exact current price?**  
    No. It predicts a broad category based on the dataset patterns.

20. **What can be improved in future?**  
    Add more recent Indian-market records, use cross-validation, monitor changing prices, and compare additional algorithms.
