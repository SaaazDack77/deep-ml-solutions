def early_stopping(val_losses, patience, min_delta):
    best_loss = val_losses[0]
    best_epoch = 0
    wait = 0

    for epoch in range(1, len(val_losses)):
        loss = val_losses[epoch]

        if loss < best_loss - min_delta:
            best_loss = loss
            best_epoch = epoch
            wait = 0
        else:
            wait += 1
            if wait >= patience:
                return (epoch, best_epoch)

    return (len(val_losses) - 1, best_epoch)

# Bu fonksiyon, doğrulama kaybı listesine göre eğitimin hangi epoch'ta durdurulacağını ve en iyi epoch'u döndürür.
# This function decides when to stop training early and returns the stop epoch and best epoch based on validation losses.
