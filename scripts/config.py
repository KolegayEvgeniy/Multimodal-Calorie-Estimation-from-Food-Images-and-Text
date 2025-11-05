class Config:
    TEXT_MODEL_NAME = "bert-base-uncased"
    IMAGE_MODEL_NAME = "tf_efficientnet_b4"

    TEXT_MODEL_UNFREEZE = "encoder.layer.11|pooler"
    IMAGE_MODEL_UNFREEZE = "blocks.4|blocks.5|blocks.6|conv_head|bn2"

    BATCH_SIZE = 8
    TEXT_LR = 3e-5
    IMAGE_LR = 5e-5
    REGRESSOR_LR = 5e-4
    ATTENTION_LR = 1e-4
    EPOCHS = 10
    DROPOUT_PROB = 0.20
    HIDDEN_DIM = 256

    BEST_LOSS = 50

    TRAIN_DF_PATH = "./data/train_dataset.csv"
    VAL_DF_PATH = "./data/test_dataset.csv"
    


CONFIG = Config()
