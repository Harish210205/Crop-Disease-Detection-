"""
LeafSense Pro — AI Model Training Script
Train MobileNetV2 on the PlantVillage dataset.

Usage:
    python train_model.py --data dataset/ --epochs 15 --batch 32

Requirements:
    pip install tensorflow keras pillow numpy scikit-learn matplotlib
"""
import os, json, argparse
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

try:
    import tensorflow as tf
    from tensorflow.keras.applications import MobileNetV2
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import GlobalAveragePooling2D, Dense, Dropout, BatchNormalization
    from tensorflow.keras.callbacks import (ModelCheckpoint, EarlyStopping,
                                            ReduceLROnPlateau, TensorBoard)
    from tensorflow.keras.optimizers import Adam
    from sklearn.metrics import classification_report, confusion_matrix
    print(f"✓ TensorFlow {tf.__version__} ready")
except ImportError:
    print("✗ TensorFlow not installed. Run: pip install tensorflow")
    exit(1)

# ── Config ─────────────────────────────────────────────────────────
IMG_SIZE    = 224
BATCH_SIZE  = 32
EPOCHS      = 15
FINETUNE    = True
FINETUNE_AT = 100          # Unfreeze from this layer index onward
MODEL_DIR   = "models"
MODEL_PATH  = os.path.join(MODEL_DIR, "plant_model.h5")
LOG_DIR     = "logs"

os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

def build_generators(data_dir, batch_size=BATCH_SIZE):
    """Build train / validation / test ImageDataGenerators."""
    print(f"\n📂 Loading data from: {data_dir}")

    train_aug = ImageDataGenerator(
        rescale=1./255,
        rotation_range=25,
        width_shift_range=0.15,
        height_shift_range=0.15,
        shear_range=0.1,
        zoom_range=0.2,
        horizontal_flip=True,
        brightness_range=[0.8, 1.2],
        fill_mode="nearest",
    )
    val_aug = ImageDataGenerator(rescale=1./255)

    train_gen = train_aug.flow_from_directory(
        os.path.join(data_dir, "train"),
        target_size=(IMG_SIZE, IMG_SIZE),
        batch_size=batch_size,
        class_mode="categorical",
        shuffle=True,
    )
    val_gen = val_aug.flow_from_directory(
        os.path.join(data_dir, "val"),
        target_size=(IMG_SIZE, IMG_SIZE),
        batch_size=batch_size,
        class_mode="categorical",
        shuffle=False,
    )
    test_gen = val_aug.flow_from_directory(
        os.path.join(data_dir, "test"),
        target_size=(IMG_SIZE, IMG_SIZE),
        batch_size=batch_size,
        class_mode="categorical",
        shuffle=False,
    )

    # Save class names for app inference
    class_names = list(train_gen.class_indices.keys())
    with open(os.path.join(MODEL_DIR, "class_names.json"), "w") as f:
        json.dump(class_names, f, indent=2)
    print(f"✓ {len(class_names)} classes found: {class_names[:3]}…")

    return train_gen, val_gen, test_gen, class_names


def build_model(num_classes):
    """Build MobileNetV2 transfer learning model."""
    base = MobileNetV2(
        weights="imagenet",
        include_top=False,
        input_shape=(IMG_SIZE, IMG_SIZE, 3),
    )
    base.trainable = False  # Freeze base initially

    model = Sequential([
        base,
        GlobalAveragePooling2D(),
        BatchNormalization(),
        Dense(256, activation="relu"),
        Dropout(0.45),
        Dense(128, activation="relu"),
        Dropout(0.3),
        Dense(num_classes, activation="softmax"),
    ], name="LeafSense_MobileNetV2")

    model.compile(
        optimizer=Adam(learning_rate=1e-3),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )
    model.summary()
    return model, base


def get_callbacks(phase="transfer"):
    """Return training callbacks."""
    ts = datetime.now().strftime("%Y%m%d_%H%M")
    return [
        ModelCheckpoint(
            MODEL_PATH, monitor="val_accuracy",
            save_best_only=True, verbose=1,
        ),
        EarlyStopping(
            monitor="val_loss", patience=5,
            restore_best_weights=True, verbose=1,
        ),
        ReduceLROnPlateau(
            monitor="val_loss", factor=0.3,
            patience=3, min_lr=1e-7, verbose=1,
        ),
        TensorBoard(
            log_dir=os.path.join(LOG_DIR, f"{phase}_{ts}"),
            histogram_freq=1,
        ),
    ]


def plot_history(history, title="Training History", save_path=None):
    """Plot and save training curves."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle(title, fontsize=14, fontweight="bold")

    epochs = range(1, len(history.history["accuracy"]) + 1)

    # Accuracy
    axes[0].plot(epochs, history.history["accuracy"],    "o-", label="Train", color="#4a8c62")
    axes[0].plot(epochs, history.history["val_accuracy"],"s--",label="Validation", color="#d4a843")
    axes[0].set_title("Model Accuracy"); axes[0].set_xlabel("Epoch"); axes[0].set_ylabel("Accuracy")
    axes[0].legend(); axes[0].grid(alpha=0.3)

    # Loss
    axes[1].plot(epochs, history.history["loss"],    "o-", label="Train", color="#4a8c62")
    axes[1].plot(epochs, history.history["val_loss"],"s--",label="Validation", color="#d4a843")
    axes[1].set_title("Model Loss"); axes[1].set_xlabel("Epoch"); axes[1].set_ylabel("Loss")
    axes[1].legend(); axes[1].grid(alpha=0.3)

    plt.tight_layout()
    path = save_path or os.path.join(MODEL_DIR, "training_history.png")
    plt.savefig(path, dpi=150, bbox_inches="tight")
    print(f"✓ Training curves saved → {path}")
    plt.show()


def evaluate_model(model, test_gen, class_names):
    """Evaluate model and print metrics."""
    print("\n📊 Evaluating on test set…")
    loss, acc = model.evaluate(test_gen, verbose=1)
    print(f"\n  Test Accuracy : {acc*100:.2f}%")
    print(f"  Test Loss     : {loss:.4f}")

    # Per-class report
    preds = model.predict(test_gen, verbose=1)
    y_pred = np.argmax(preds, axis=1)
    y_true = test_gen.classes
    print("\n📋 Classification Report:")
    print(classification_report(y_true, y_pred, target_names=class_names, digits=3))

    return acc


def train(data_dir, epochs=EPOCHS, batch_size=BATCH_SIZE, finetune=FINETUNE):
    print("\n" + "═"*60)
    print("   LeafSense Pro — Model Training")
    print("═"*60)

    train_gen, val_gen, test_gen, class_names = build_generators(data_dir, batch_size)
    num_classes = len(class_names)

    # Phase 1: Transfer Learning (frozen base)
    print("\n🔒 Phase 1 — Transfer Learning (frozen base)")
    model, base = build_model(num_classes)
    h1 = model.fit(
        train_gen,
        validation_data=val_gen,
        epochs=min(epochs, 10),
        callbacks=get_callbacks("transfer"),
        verbose=1,
    )

    # Phase 2: Fine-tuning (unfreeze top layers)
    if finetune:
        print(f"\n🔓 Phase 2 — Fine-tuning (unfreezing from layer {FINETUNE_AT})")
        base.trainable = True
        for layer in base.layers[:FINETUNE_AT]:
            layer.trainable = False

        model.compile(
            optimizer=Adam(learning_rate=1e-4),
            loss="categorical_crossentropy",
            metrics=["accuracy"],
        )
        h2 = model.fit(
            train_gen,
            validation_data=val_gen,
            epochs=epochs,
            initial_epoch=min(epochs, 10),
            callbacks=get_callbacks("finetune"),
            verbose=1,
        )
        # Merge histories for plotting
        for key in h1.history:
            h1.history[key] += h2.history.get(key, [])

    plot_history(h1, title="LeafSense — MobileNetV2 Training")
    acc = evaluate_model(model, test_gen, class_names)

    # Save final model
    model.save(MODEL_PATH)
    print(f"\n✅ Model saved → {MODEL_PATH}")
    print(f"   Final test accuracy: {acc*100:.2f}%")
    print("\nTo use in the Flask app, run:  python app.py\n")
    return model


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train LeafSense plant disease model")
    parser.add_argument("--data",    default="dataset", help="Path to dataset folder")
    parser.add_argument("--epochs",  type=int, default=15, help="Total training epochs")
    parser.add_argument("--batch",   type=int, default=32, help="Batch size")
    parser.add_argument("--no-finetune", action="store_true", help="Skip fine-tuning phase")
    args = parser.parse_args()

    if not os.path.exists(args.data):
        print(f"✗ Dataset folder not found: {args.data}")
        print("  Download PlantVillage from: https://www.kaggle.com/emmarex/plantdisease")
        print("  Expected structure:")
        print("    dataset/train/<ClassName>/image.jpg")
        print("    dataset/val/<ClassName>/image.jpg")
        print("    dataset/test/<ClassName>/image.jpg")
        exit(1)

    train(args.data, args.epochs, args.batch, not args.no_finetune)
