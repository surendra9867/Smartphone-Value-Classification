# SmartSpec – CSD 302 Viva Questions and Short Answers

1. **What is SmartSpec?**  
   It is a machine-learning project that classifies smartphones into broad price categories using their specifications.

2. **What type of machine learning is used?**  
   Supervised learning, because the dataset has labels created from known prices.

3. **Is this classification or regression?**  
   Classification, because the output is one of four categories.

4. **What are the four categories?**  
   Budget, Mid-range, Upper-mid-range and Premium.

5. **What is the dataset source?**  
   The Smartphone Models Dataset on Kaggle.

6. **What is data cleaning?**  
   Detecting and handling invalid, missing, duplicate or inconsistent data.

7. **What is EDA?**  
   Exploratory Data Analysis; it uses summaries and charts to understand the dataset.

8. **What is feature engineering?**  
   Creating or transforming useful variables for a machine-learning model.

9. **What is target leakage in SmartSpec?**  
   It would happen if the actual price were used as an input even though price creates the target category. We exclude price from model inputs.

10. **Why exclude the model name?**  
    It is an identifier and may not generalize to unseen phone models.

11. **Why use train/test split?**  
    To keep some records unseen during training and evaluate generalization.

12. **Why use a pipeline?**  
    To fit imputation, scaling and encoding only on the training data and avoid leakage.

13. **What is one-hot encoding?**  
    It converts categorical values into numeric indicator columns.

14. **Why scale numeric features?**  
    Scaling helps scale-sensitive algorithms such as Logistic Regression.

15. **Which algorithms are compared?**  
    Logistic Regression, Decision Tree and Random Forest.

16. **What is Random Forest?**  
    An ensemble that combines predictions from many decision trees.

17. **What is hyperparameter tuning?**  
    Searching for model settings that improve validation performance.

18. **What is cross-validation?**  
    Repeatedly training and validating on different folds of the training data.

19. **Why is the test set kept separate during tuning?**  
    To avoid using the final evaluation data to choose model settings.

20. **What is accuracy?**  
    The fraction of all predictions that are correct.

21. **What is precision?**  
    Of the records predicted as a class, how many truly belong to that class.

22. **What is recall?**  
    Of the records that truly belong to a class, how many the model identifies.

23. **What is F1-score?**  
    A combined measure of precision and recall.

24. **Why report macro F1 as well as weighted F1?**  
    Macro F1 gives each class equal weight; weighted F1 accounts for class frequency.

25. **What is a confusion matrix?**  
    A table comparing actual classes with predicted classes.

26. **What is overfitting?**  
    When a model learns training data too closely and performs poorly on new data.

27. **What is one ethical issue?**  
    The dataset may over-represent certain brands or market segments, causing biased predictions.

28. **Does SmartSpec predict an exact current price?**  
    No. It predicts a broad category based on the dataset patterns.

29. **Why is the Kaggle licence important?**  
    It tells us what reuse and redistribution are permitted.

30. **What can be improved in future?**  
    Add newer and more diverse data, perform external validation and compare more algorithms.
