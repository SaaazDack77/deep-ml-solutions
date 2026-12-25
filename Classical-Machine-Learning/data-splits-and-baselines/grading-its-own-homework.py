def honest_score(predictions, answers, trained_on):
    # predictions: what the model guessed for each of this month's customers, 1 = comes back, 0 = doesn't (a numpy array)
    # answers: what each customer really did, 1 = came back, 0 = didn't (a numpy array)
    # trained_on: 1 where the model was trained on that customer (it saw the answer), else 0 (a numpy array)
    # return the model's score: higher is better
    
    unseen = (trained_on == 0)
    
    correct = (predictions[unseen] == answers[unseen])

    return correct.mean()

# Bu fonksiyon, modelin daha önce hiç görmediği müşteriler üzerindeki doğru tahmin oranını hesaplayarak genelleme başarısını gösteren tek bir puan döndürür.
# This function calculates the accuracy of the model on unseen customers and returns a single score representing its generalization performance.
