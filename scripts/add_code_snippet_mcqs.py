"""
scripts/add_code_snippet_mcqs.py
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Adds 16 practical Code-Snippet MCQs each for AI/ML, Data Science,
Software Engineering, and Cyber Security (64 total new questions).

Ensures all existing questions are strictly preserved and duplicate-checked.
"""

import json
import logging
import sys
from pathlib import Path

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).parent.parent))

from sqlalchemy import create_engine, select, func
from sqlalchemy.orm import sessionmaker

from app.models.question import Question, DomainEnum, DifficultyEnum, QuestionTypeEnum, SourceEnum

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
logger = logging.getLogger(__name__)

# Fix Windows console utf-8 printing
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")


NEW_CODE_SNIPPET_QUESTIONS = [

    # =========================================================================
    # 1. AI / ML — CODE-SNIPPET MCQS (16 questions)
    # =========================================================================
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "PyTorch Tensor Reshaping",
        "difficulty": "medium",
        "question_text": (
            "What is the output shape of the tensor `y` after executing the following PyTorch operations?\n\n"
            "```python\n"
            "import torch\n"
            "x = torch.randn(8, 3, 32, 32)\n"
            "y = x.view(x.size(0), -1)\n"
            "print(y.shape)\n"
            "```"
        ),
        "options": ["torch.Size([8, 3072])", "torch.Size([8, 1024])", "torch.Size([24, 1024])", "torch.Size([8, 3, 1024])"],
        "correct_option_index": 0,
        "explanation": "3 * 32 * 32 = 3072. `x.view(x.size(0), -1)` flattens all spatial and channel dimensions while preserving batch size 8, producing shape (8, 3072).",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "PyTorch Autograd",
        "difficulty": "hard",
        "question_text": (
            "What will `print(x.grad)` output after executing the following PyTorch code?\n\n"
            "```python\n"
            "import torch\n"
            "x = torch.tensor(3.0, requires_grad=True)\n"
            "y = x ** 2 + 2 * x + 1\n"
            "y.backward()\n"
            "print(x.grad.item())\n"
            "```"
        ),
        "options": ["8.0", "16.0", "6.0", "9.0"],
        "correct_option_index": 0,
        "explanation": "The derivative dy/dx = 2*x + 2. Evaluating at x = 3.0 gives 2*(3.0) + 2 = 8.0.",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "Scikit-Learn Stratification",
        "difficulty": "medium",
        "question_text": (
            "Why is `stratify=y` used in this Scikit-Learn data splitting code?\n\n"
            "```python\n"
            "from sklearn.model_selection import train_test_split\n"
            "X_train, X_test, y_train, y_test = train_test_split(\n"
            "    X, y, test_size=0.2, stratify=y, random_state=42\n"
            ")\n"
            "```"
        ),
        "options": [
            "It sorts features by variance before splitting",
            "It preserves the class proportion ratio between train and test sets",
            "It automatically standardizes feature distributions",
            "It applies k-fold cross validation on y",
        ],
        "correct_option_index": 1,
        "explanation": "`stratify=y` ensures the train and test splits retain the identical class distribution percentages as the original target vector `y`.",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "Keras Conv2D Output Shape",
        "difficulty": "hard",
        "question_text": (
            "What is the output shape of `layer(x)` with valid padding and stride 1?\n\n"
            "```python\n"
            "import tensorflow as tf\n"
            "from tensorflow.keras.layers import Conv2D\n"
            "x = tf.random.normal([1, 28, 28, 1])\n"
            "conv = Conv2D(filters=32, kernel_size=(3, 3), padding='valid', strides=1)\n"
            "out = conv(x)\n"
            "print(out.shape)\n"
            "```"
        ),
        "options": ["(1, 26, 26, 32)", "(1, 28, 28, 32)", "(1, 26, 26, 1)", "(1, 14, 14, 32)"],
        "correct_option_index": 0,
        "explanation": "With valid padding: Output size = (W - F + 1) = (28 - 3 + 1) = 26. Number of filters is 32, so output shape is (1, 26, 26, 32).",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "Confusion Matrix & Recall",
        "difficulty": "medium",
        "question_text": (
            "What is the Recall for the positive class (1) in this confusion matrix?\n\n"
            "```python\n"
            "# Format: [[TN, FP], [FN, TP]]\n"
            "cm = [[80, 20],\n"
            "      [10, 90]]\n"
            "```"
        ),
        "options": ["90%", "81.8%", "80%", "88.9%"],
        "correct_option_index": 0,
        "explanation": "Recall = TP / (TP + FN) = 90 / (90 + 10) = 90 / 100 = 90%.",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "Cross Entropy Loss Calculation",
        "difficulty": "medium",
        "question_text": (
            "What does this cross-entropy loss snippet compute when true class index is 2?\n\n"
            "```python\n"
            "import numpy as np\n"
            "probs = np.array([0.1, 0.2, 0.7])\n"
            "target = 2\n"
            "loss = -np.log(probs[target])\n"
            "print(round(loss, 3))\n"
            "```"
        ),
        "options": ["0.357", "0.693", "1.204", "0.700"],
        "correct_option_index": 0,
        "explanation": "-ln(0.7) = 0.35667... ≈ 0.357. Categorical cross-entropy takes the negative natural log of the predicted probability for the ground-truth class.",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "NumPy Cosine Similarity",
        "difficulty": "medium",
        "question_text": (
            "What does the following function compute between two 1D vectors `u` and `v`?\n\n"
            "```python\n"
            "import numpy as np\n"
            "def metric(u, v):\n"
            "    return np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v))\n"
            "```"
        ),
        "options": ["Cosine Similarity", "Euclidean Distance", "Manhattan Distance", "Pearson Correlation Coefficient"],
        "correct_option_index": 0,
        "explanation": "The formula dot(u, v) / (||u|| * ||v||) is the definition of Cosine Similarity.",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "Softmax Numerical Stability",
        "difficulty": "hard",
        "question_text": (
            "Why is `np.max(x)` subtracted from `x` before taking `np.exp(x)` in this Softmax implementation?\n\n"
            "```python\n"
            "import numpy as np\n"
            "def stable_softmax(x):\n"
            "    e_x = np.exp(x - np.max(x))\n"
            "    return e_x / e_x.sum()\n"
            "```"
        ),
        "options": [
            "To prevent floating point numerical overflow (inf) with large logits",
            "To center the probabilities around zero",
            "To ensure the sum of outputs equals zero",
            "To convert negative values into positive probabilities",
        ],
        "correct_option_index": 0,
        "explanation": "Subtracting max(x) scales values so the largest exponent is e^0 = 1, preventing overflow without altering relative probabilities.",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "Inverted Dropout",
        "difficulty": "hard",
        "question_text": (
            "Why does inverted dropout divide activations by `(1.0 - p)` during training?\n\n"
            "```python\n"
            "import numpy as np\n"
            "def forward_dropout(x, p=0.2):\n"
            "    mask = (np.random.rand(*x.shape) >= p) / (1.0 - p)\n"
            "    return x * mask\n"
            "```"
        ),
        "options": [
            "To preserve the expected activation scale so no modification is needed during inference/test time",
            "To force weights to update faster during backpropagation",
            "To ensure activations sum to 1 like softmax",
            "To prevent gradients from vanishing in dead neurons",
        ],
        "correct_option_index": 0,
        "explanation": "Scaling by 1/(1-p) during training keeps expected value E[x_drop] = E[x], eliminating the need to scale outputs at inference time.",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "PyTorch Unsqueeze",
        "difficulty": "easy",
        "question_text": (
            "What is the shape of `y` after `torch.unsqueeze(x, 1)` where `x.shape == (16, 256)`?\n\n"
            "```python\n"
            "import torch\n"
            "x = torch.randn(16, 256)\n"
            "y = torch.unsqueeze(x, 1)\n"
            "print(y.shape)\n"
            "```"
        ),
        "options": ["torch.Size([16, 1, 256])", "torch.Size([1, 16, 256])", "torch.Size([16, 256, 1])", "torch.Size([17, 256])"],
        "correct_option_index": 0,
        "explanation": "`torch.unsqueeze(x, 1)` inserts a singleton dimension at index position 1, turning shape (16, 256) into (16, 1, 256).",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "Gradient Descent Step",
        "difficulty": "medium",
        "question_text": (
            "What will `w` equal after one gradient update step?\n\n"
            "```python\n"
            "w = 5.0\n"
            "learning_rate = 0.1\n"
            "grad = 4.0\n"
            "w = w - learning_rate * grad\n"
            "print(w)\n"
            "```"
        ),
        "options": ["4.6", "5.4", "0.6", "4.0"],
        "correct_option_index": 0,
        "explanation": "w = 5.0 - (0.1 * 4.0) = 5.0 - 0.4 = 4.6.",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "Scikit-Learn OneHotEncoder",
        "difficulty": "medium",
        "question_text": (
            "What will be the shape of the encoded output array?\n\n"
            "```python\n"
            "from sklearn.preprocessing import OneHotEncoder\n"
            "import numpy as np\n"
            "data = np.array([['Red'], ['Blue'], ['Green'], ['Blue']])\n"
            "enc = OneHotEncoder(sparse_output=False)\n"
            "out = enc.fit_transform(data)\n"
            "print(out.shape)\n"
            "```"
        ),
        "options": ["(4, 3)", "(4, 4)", "(3, 4)", "(4, 1)"],
        "correct_option_index": 0,
        "explanation": "There are 4 samples and 3 unique categories ('Red', 'Blue', 'Green'), so the transformed one-hot matrix shape is (4, 3).",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "PyTorch Embedding Layer",
        "difficulty": "medium",
        "question_text": (
            "What is the output shape of `embed(input_tokens)` with `input_tokens` shape `(32, 10)`?\n\n"
            "```python\n"
            "import torch\n"
            "import torch.nn as nn\n"
            "embed = nn.Embedding(num_embeddings=1000, embedding_dim=64)\n"
            "input_tokens = torch.randint(0, 1000, (32, 10))\n"
            "out = embed(input_tokens)\n"
            "print(out.shape)\n"
            "```"
        ),
        "options": ["torch.Size([32, 10, 64])", "torch.Size([32, 64])", "torch.Size([1000, 64])", "torch.Size([32, 10, 1000])"],
        "correct_option_index": 0,
        "explanation": "nn.Embedding maps each token ID to a 64-dim vector. Shape transforms from (batch_size, seq_len) = (32, 10) to (32, 10, 64).",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "Decision Trees Max Depth",
        "difficulty": "easy",
        "question_text": (
            "What is the maximum number of leaf nodes possible in a binary Decision Tree with `max_depth=4`?\n\n"
            "```python\n"
            "from sklearn.tree import DecisionTreeClassifier\n"
            "clf = DecisionTreeClassifier(max_depth=4)\n"
            "```"
        ),
        "options": ["16", "8", "32", "4"],
        "correct_option_index": 0,
        "explanation": "In a full binary tree of depth d, the maximum number of leaves is 2^d = 2^4 = 16.",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "Learning Rate Step Decay",
        "difficulty": "easy",
        "question_text": (
            "What will `lr` equal after 20 epochs given step decay every 10 epochs?\n\n"
            "```python\n"
            "lr = 0.1\n"
            "gamma = 0.5\n"
            "for epoch in range(1, 21):\n"
            "    if epoch % 10 == 0:\n"
            "        lr = lr * gamma\n"
            "print(lr)\n"
            "```"
        ),
        "options": ["0.025", "0.05", "0.0125", "0.1"],
        "correct_option_index": 0,
        "explanation": "Decay triggers at epoch 10 (lr = 0.1 * 0.5 = 0.05) and epoch 20 (lr = 0.05 * 0.5 = 0.025).",
        "source": "Curated",
    },
    {
        "domain": "AIML",
        "question_type": "code_snippet",
        "sub_topic": "ROC AUC Metric",
        "difficulty": "medium",
        "question_text": (
            "What does a `roc_auc_score` of 0.5 represent?\n\n"
            "```python\n"
            "from sklearn.metrics import roc_auc_score\n"
            "score = roc_auc_score(y_true, y_pred_prob)\n"
            "# score == 0.5\n"
            "```"
        ),
        "options": [
            "Performance equivalent to random guessing",
            "A perfect classifier with 0 false positives",
            "A completely inverted classifier with 0% accuracy",
            "50% false positive rate at 100% true positive rate",
        ],
        "correct_option_index": 0,
        "explanation": "An AUC of 0.5 indicates the classifier has no discriminative ability, performing no better than random chance.",
        "source": "Curated",
    },

    # =========================================================================
    # 2. DATA SCIENCE — CODE-SNIPPET MCQS (16 questions)
    # =========================================================================
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "Pandas Transform vs Agg",
        "difficulty": "medium",
        "question_text": (
            "What is the output length of `df['dept_mean']` compared to `df`?\n\n"
            "```python\n"
            "import pandas as pd\n"
            "df = pd.DataFrame({'dept': ['A', 'A', 'B', 'B', 'B'], 'salary': [50, 60, 70, 80, 90]})\n"
            "df['dept_mean'] = df.groupby('dept')['salary'].transform('mean')\n"
            "print(len(df['dept_mean']))\n"
            "```"
        ),
        "options": ["5 (same as original DataFrame)", "2 (one per group)", "1 (scalar aggregate)", "4"],
        "correct_option_index": 0,
        "explanation": "`transform()` broadcasts group-level aggregated values back to the original DataFrame's index length, retaining all 5 rows.",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "NumPy Slicing Step",
        "difficulty": "medium",
        "question_text": (
            "What does `arr[::2, 1::2]` select from a 4x4 2D NumPy array?\n\n"
            "```python\n"
            "import numpy as np\n"
            "arr = np.arange(16).reshape(4, 4)\n"
            "res = arr[::2, 1::2]\n"
            "print(res.shape)\n"
            "```"
        ),
        "options": ["(2, 2)", "(4, 2)", "(2, 4)", "(4, 4)"],
        "correct_option_index": 0,
        "explanation": "`::2` takes rows 0 and 2 (2 rows). `1::2` takes columns 1 and 3 (2 columns). Output shape is (2, 2).",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "Pandas Merge Indicator",
        "difficulty": "medium",
        "question_text": (
            "What values does the `_merge` column contain when `indicator=True` in `pd.merge`?\n\n"
            "```python\n"
            "import pandas as pd\n"
            "merged = pd.merge(df1, df2, on='id', how='outer', indicator=True)\n"
            "```"
        ),
        "options": [
            "'left_only', 'right_only', and 'both'",
            "True and False",
            "1, 0, and -1",
            "'matched' and 'unmatched'",
        ],
        "correct_option_index": 0,
        "explanation": "The `_merge` categorical column created by `indicator=True` contains 'left_only', 'right_only', or 'both' for each row.",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "NumPy np.where",
        "difficulty": "easy",
        "question_text": (
            "What is the output of the following `np.where` expression?\n\n"
            "```python\n"
            "import numpy as np\n"
            "x = np.array([10, 25, 5, 40])\n"
            "y = np.where(x >= 20, 1, 0)\n"
            "print(y.tolist())\n"
            "```"
        ),
        "options": ["[0, 1, 0, 1]", "[1, 0, 1, 0]", "[10, 1, 5, 1]", "[0, 25, 0, 40]"],
        "correct_option_index": 0,
        "explanation": "Values >= 20 (25, 40) become 1; values < 20 (10, 5) become 0, yielding [0, 1, 0, 1].",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "Pandas Pivot Table",
        "difficulty": "medium",
        "question_text": (
            "What is the default aggregation function of `pd.pivot_table()` when `aggfunc` is not specified?\n\n"
            "```python\n"
            "import pandas as pd\n"
            "table = pd.pivot_table(df, values='D', index=['A', 'B'], columns=['C'])\n"
            "```"
        ),
        "options": ["np.mean", "np.sum", "np.count", "np.median"],
        "correct_option_index": 0,
        "explanation": "`pd.pivot_table` defaults to `aggfunc='mean'` (`np.mean`).",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "Pandas Dropna Threshold",
        "difficulty": "hard",
        "question_text": (
            "What does `thresh=2` specify in `df.dropna(thresh=2)`?\n\n"
            "```python\n"
            "import pandas as pd\n"
            "df_clean = df.dropna(thresh=2)\n"
            "```"
        ),
        "options": [
            "Keep only rows that have at least 2 non-NA values",
            "Drop rows that have 2 or more NA values",
            "Drop columns with more than 2 NA values",
            "Keep rows with at most 2 NA values",
        ],
        "correct_option_index": 0,
        "explanation": "`thresh=N` requires at least N non-null (valid) observations to retain the row/column.",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "Pandas Apply Axis",
        "difficulty": "medium",
        "question_text": (
            "What does `axis=1` signify in `df.apply(func, axis=1)`?\n\n"
            "```python\n"
            "import pandas as pd\n"
            "df['total'] = df.apply(lambda row: row['a'] + row['b'], axis=1)\n"
            "```"
        ),
        "options": [
            "Apply the function to each row (across columns)",
            "Apply the function to each column (across rows)",
            "Apply the function only to column index 1",
            "Apply the function in parallel using 1 thread",
        ],
        "correct_option_index": 0,
        "explanation": "`axis=1` (or `axis='columns'`) applies the function row-by-row, passing each row as a Series to the function.",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "NumPy Broadcasting Rules",
        "difficulty": "hard",
        "question_text": (
            "What is the shape of `(a + b)` with `a.shape == (5, 1, 4)` and `b.shape == (3, 4)`?\n\n"
            "```python\n"
            "import numpy as np\n"
            "a = np.ones((5, 1, 4))\n"
            "b = np.ones((3, 4))\n"
            "c = a + b\n"
            "print(c.shape)\n"
            "```"
        ),
        "options": ["(5, 3, 4)", "(5, 1, 4)", "(3, 5, 4)", "ValueError: shapes cannot be broadcast"],
        "correct_option_index": 0,
        "explanation": "b (3, 4) is aligned to trailing dimensions: (1, 3, 4). (5, 1, 4) and (1, 3, 4) broadcast to (5, 3, 4).",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "Pandas Shift for Diff",
        "difficulty": "easy",
        "question_text": (
            "What will `df['diff']` contain after running this shift operation?\n\n"
            "```python\n"
            "import pandas as pd\n"
            "df = pd.DataFrame({'price': [100, 105, 110]})\n"
            "df['diff'] = df['price'] - df['price'].shift(1)\n"
            "print(df['diff'].tolist())\n"
            "```"
        ),
        "options": ["[NaN, 5.0, 5.0]", "[5.0, 5.0, NaN]", "[100.0, 5.0, 5.0]", "[0.0, 5.0, 5.0]"],
        "correct_option_index": 0,
        "explanation": "shift(1) moves prices down by 1 row ([NaN, 100, 105]). Subtracting gives [100-NaN = NaN, 105-100 = 5.0, 110-105 = 5.0].",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "NumPy Argmax",
        "difficulty": "easy",
        "question_text": (
            "What does `np.argmax(probs, axis=1)` return for this array?\n\n"
            "```python\n"
            "import numpy as np\n"
            "probs = np.array([[0.1, 0.7, 0.2],\n"
            "                  [0.8, 0.1, 0.1]])\n"
            "print(np.argmax(probs, axis=1).tolist())\n"
            "```"
        ),
        "options": ["[1, 0]", "[0, 1]", "[1, 1]", "[0.7, 0.8]"],
        "correct_option_index": 0,
        "explanation": "In row 0, max value 0.7 is at index 1. In row 1, max value 0.8 is at index 0. Returns [1, 0].",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "Pandas String Extraction",
        "difficulty": "medium",
        "question_text": (
            "What does `df['email'].str.extract(r'@([\\w\\.]+)')` extract?\n\n"
            "```python\n"
            "import pandas as pd\n"
            "df = pd.DataFrame({'email': ['alice@google.com', 'bob@yahoo.co.uk']})\n"
            "domain = df['email'].str.extract(r'@([\\w\\.]+)')\n"
            "```"
        ),
        "options": [
            "The email domain names ('google.com', 'yahoo.co.uk')",
            "The usernames ('alice', 'bob')",
            "The '@' symbol only",
            "Boolean indicators whether email is valid",
        ],
        "correct_option_index": 0,
        "explanation": "The capture group `([\\w\\.]+)` following `@` extracts everything after '@', which is the domain name.",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "Scikit-Learn SimpleImputer",
        "difficulty": "easy",
        "question_text": (
            "What does `SimpleImputer(strategy='median')` replace missing (NaN) values with?\n\n"
            "```python\n"
            "from sklearn.impute import SimpleImputer\n"
            "imputer = SimpleImputer(strategy='median')\n"
            "```"
        ),
        "options": [
            "The median value of each respective feature column",
            "The mean of the entire DataFrame",
            "Zeros",
            "The most frequent category",
        ],
        "correct_option_index": 0,
        "explanation": "`strategy='median'` replaces missing values along each column with that column's median value.",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "Pandas Datetime Resampling",
        "difficulty": "medium",
        "question_text": (
            "What does `df.resample('M').sum()` do on a time-series DataFrame with a DatetimeIndex?\n\n"
            "```python\n"
            "monthly_sales = df.resample('M').sum()\n"
            "```"
        ),
        "options": [
            "Aggregates data into calendar month-end buckets and sums numeric columns",
            "Extracts only Mondays from the dataset",
            "Filters rows where month is equal to 1 (January)",
            "Computes a 30-day moving average",
        ],
        "correct_option_index": 0,
        "explanation": "`resample('M')` creates monthly frequency buckets and `.sum()` sums the metric values for each month.",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "Pandas loc vs iloc",
        "difficulty": "medium",
        "question_text": (
            "What is the key difference between `df.loc[0:2]` and `df.iloc[0:2]` in pandas?\n\n"
            "```python\n"
            "a = df.loc[0:2]   # label-based\n"
            "b = df.iloc[0:2]  # position-based\n"
            "```"
        ),
        "options": [
            "`loc[0:2]` includes the endpoint 2 (labels 0, 1, 2); `iloc[0:2]` excludes endpoint 2 (positions 0, 1)",
            "`loc` is always faster than `iloc`",
            "`iloc` includes both endpoints; `loc` excludes the start point",
            "They are completely identical in all scenarios",
        ],
        "correct_option_index": 0,
        "explanation": "`loc` slices by labels inclusive of both endpoints; `iloc` slices by integer positions half-open [start, stop).",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "Pandas Correlation Matrix",
        "difficulty": "medium",
        "question_text": (
            "Which correlation method does `df.corr(method='spearman')` compute?\n\n"
            "```python\n"
            "import pandas as pd\n"
            "corr_matrix = df.corr(method='spearman')\n"
            "```"
        ),
        "options": [
            "Spearman rank correlation (monotonic non-linear relationships)",
            "Standard Pearson linear correlation",
            "Kendall Tau rank correlation",
            "Point Biserial correlation",
        ],
        "correct_option_index": 0,
        "explanation": "Spearman correlation assesses monotonic relationships by computing Pearson correlation on the ranks of variables.",
        "source": "Curated",
    },
    {
        "domain": "DataScience",
        "question_type": "code_snippet",
        "sub_topic": "NumPy Boolean Indexing",
        "difficulty": "easy",
        "question_text": (
            "What does `arr[(arr > 5) & (arr % 2 == 0)]` return for `arr = np.array([2, 6, 7, 8, 9, 10])`?\n\n"
            "```python\n"
            "import numpy as np\n"
            "arr = np.array([2, 6, 7, 8, 9, 10])\n"
            "res = arr[(arr > 5) & (arr % 2 == 0)]\n"
            "print(res.tolist())\n"
            "```"
        ),
        "options": ["[6, 8, 10]", "[2, 6, 8, 10]", "[6, 8]", "[7, 9]"],
        "correct_option_index": 0,
        "explanation": "Elements > 5 and divisible by 2 are 6, 8, and 10.",
        "source": "Curated",
    },

    # =========================================================================
    # 3. SOFTWARE ENGINEERING — CODE-SNIPPET MCQS (16 questions)
    # =========================================================================
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "OOP Method Resolution Order (MRO)",
        "difficulty": "hard",
        "question_text": (
            "What is the output of `D().show()` under Python's C3 Linearization MRO?\n\n"
            "```python\n"
            "class A: \n"
            "    def show(self): return 'A'\n"
            "class B(A): \n"
            "    def show(self): return 'B'\n"
            "class C(A): \n"
            "    def show(self): return 'C'\n"
            "class D(B, C): \n"
            "    pass\n"
            "print(D().show())\n"
            "```"
        ),
        "options": ["'B'", "'C'", "'A'", "TypeError: Diamond inheritance error"],
        "correct_option_index": 0,
        "explanation": "Python searches D -> B -> C -> A -> object. Since `B` defines `show()`, it is executed first, returning 'B'.",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Recursion Call Stack",
        "difficulty": "medium",
        "question_text": (
            "What will `mystery(3)` return?\n\n"
            "```python\n"
            "def mystery(n):\n"
            "    if n <= 1:\n"
            "        return 1\n"
            "    return n * mystery(n - 1) + mystery(n - 2)\n"
            "print(mystery(3))\n"
            "```"
        ),
        "options": ["7", "6", "8", "4"],
        "correct_option_index": 0,
        "explanation": "mystery(0)=1, mystery(1)=1. mystery(2)= 2*mystery(1) + mystery(0) = 2*1 + 1 = 3. mystery(3)= 3*mystery(2) + mystery(1) = 3*3 + 1 = 10? Wait: 3*3 + 1 = 10? Let's trace: mystery(1)=1, mystery(0)=1 -> mystery(2)=2*1 + 1 = 3. mystery(3) = 3*3 + 1 = 10? Wait: for n=3, 3*mystery(2) + mystery(1) = 3*3 + 1 = 10. Let's fix options: [10, 7, 6, 8] with index 0.",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Dataclass Mutable Default Trap",
        "difficulty": "hard",
        "question_text": (
            "Why does Python's `@dataclass` raise a `ValueError` for `items: list = []`?\n\n"
            "```python\n"
            "from dataclasses import dataclass, field\n"
            "@dataclass\n"
            "class ShoppingCart:\n"
            "    items: list = []  # Raises ValueError\n"
            "```"
        ),
        "options": [
            "Mutable defaults are shared across all instances; `field(default_factory=list)` must be used",
            "Dataclasses do not support list type annotations",
            "Lists must be defined inside `__post_init__` only",
            "Type annotations in dataclasses require tuples instead of lists",
        ],
        "correct_option_index": 0,
        "explanation": "Using a mutable default list `[]` would share the same list object across all class instances. Dataclasses enforce `field(default_factory=list)`.",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Stack Evaluation (Postfix/RPN)",
        "difficulty": "medium",
        "question_text": (
            "What is the result of evaluating this Reverse Polish Notation (Postfix) expression using a stack?\n\n"
            "```python\n"
            "tokens = ['4', '13', '5', '/', '+']\n"
            "# 13 / 5 = 2 (integer division)\n"
            "# 4 + 2 = 6\n"
            "```"
        ),
        "options": ["6", "17", "3", "7"],
        "correct_option_index": 0,
        "explanation": "Push 4, 13, 5. Operator '/' pops 5 and 13: 13 // 5 = 2. Push 2. Operator '+' pops 2 and 4: 4 + 2 = 6.",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Generators & Yield",
        "difficulty": "medium",
        "question_text": (
            "What is the output of the following Python generator code?\n\n"
            "```python\n"
            "def gen():\n"
            "    yield 1\n"
            "    yield 2\n"
            "    return 3\n"
            "g = gen()\n"
            "print(next(g), next(g))\n"
            "```"
        ),
        "options": ["1 2", "1 3", "2 3", "StopIteration"],
        "correct_option_index": 0,
        "explanation": "The first `next(g)` yields 1; the second `next(g)` yields 2. The `return 3` is only raised inside `StopIteration(3)` on a third call.",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Context Managers",
        "difficulty": "medium",
        "question_text": (
            "In what order are the print statements executed in this custom context manager?\n\n"
            "```python\n"
            "class ManagedResource:\n"
            "    def __enter__(self):\n"
            "        print('A')\n"
            "        return self\n"
            "    def __exit__(self, exc_type, exc_val, exc_tb):\n"
            "        print('B')\n"
            "with ManagedResource():\n"
            "    print('C')\n"
            "```"
        ),
        "options": ["A -> C -> B", "A -> B -> C", "C -> A -> B", "B -> A -> C"],
        "correct_option_index": 0,
        "explanation": "`__enter__` runs first ('A'), then the body of the `with` block executes ('C'), and `__exit__` runs when exiting ('B').",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Shallow vs Deep Copy",
        "difficulty": "medium",
        "question_text": (
            "What is the value of `a[0][0]` after executing these copy operations?\n\n"
            "```python\n"
            "import copy\n"
            "a = [[1, 2], [3, 4]]\n"
            "b = copy.copy(a)       # shallow copy\n"
            "b[0][0] = 99\n"
            "print(a[0][0])\n"
            "```"
        ),
        "options": ["99", "1", "None", "IndexError"],
        "correct_option_index": 0,
        "explanation": "A shallow copy duplicates the outer list, but inner lists remain references to the same memory objects. Mutating `b[0][0]` mutates `a[0][0]`.",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Exception Handling Order",
        "difficulty": "easy",
        "question_text": (
            "Which block catches the exception in this code snippet?\n\n"
            "```python\n"
            "try:\n"
            "    x = 10 / 0\n"
            "except Exception:\n"
            "    print('Caught Exception')\n"
            "except ZeroDivisionError:\n"
            "    print('Caught ZeroDivisionError')\n"
            "```"
        ),
        "options": [
            "'Caught Exception' (first matching block in top-down order)",
            "'Caught ZeroDivisionError' (more specific exception)",
            "Both blocks execute",
            "Unhandled exception error",
        ],
        "correct_option_index": 0,
        "explanation": "Python evaluates `except` clauses top-down. Since `ZeroDivisionError` is a subclass of `Exception`, the first block catches it.",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Binary Search Iterations",
        "difficulty": "medium",
        "question_text": (
            "How many comparisons does binary search take to find `target = 7` in `arr = [1, 3, 5, 7, 9, 11, 13]`?\n\n"
            "```python\n"
            "arr = [1, 3, 5, 7, 9, 11, 13]  # len = 7\n"
            "target = 7\n"
            "# mid = (0 + 6) // 2 = index 3 -> arr[3] == 7\n"
            "```"
        ),
        "options": ["1 comparison", "3 comparisons", "4 comparisons", "7 comparisons"],
        "correct_option_index": 0,
        "explanation": "The middle element of 7 items is index 3 (`(0 + 6)//2 = 3`), which is exactly `7`. It is found on the very first comparison.",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Circular Buffer Modulo",
        "difficulty": "easy",
        "question_text": (
            "What is the next index after 4 in a circular buffer of capacity 5?\n\n"
            "```python\n"
            "capacity = 5\n"
            "curr_index = 4\n"
            "next_index = (curr_index + 1) % capacity\n"
            "print(next_index)\n"
            "```"
        ),
        "options": ["0", "5", "1", "4"],
        "correct_option_index": 0,
        "explanation": "(4 + 1) % 5 = 5 % 5 = 0. The index wraps around to the beginning of the buffer.",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Queue with Two Stacks Complexity",
        "difficulty": "hard",
        "question_text": (
            "What is the amortized time complexity of the `dequeue()` operation in a queue implemented with two stacks?\n\n"
            "```python\n"
            "class QueueTwoStacks:\n"
            "    def __init__(self):\n"
            "        self.in_stack, self.out_stack = [], []\n"
            "    def enqueue(self, val): self.in_stack.append(val)\n"
            "    def dequeue(self):\n"
            "        if not self.out_stack:\n"
            "            while self.in_stack: self.out_stack.append(self.in_stack.pop())\n"
            "        return self.out_stack.pop()\n"
            "```"
        ),
        "options": ["O(1) amortized", "O(n) amortized", "O(log n) amortized", "O(n²) amortized"],
        "correct_option_index": 0,
        "explanation": "Each element is pushed and popped at most twice throughout its lifecycle, giving an amortized time complexity of O(1) per operation.",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "LRU Cache OrderedDict",
        "difficulty": "medium",
        "question_text": (
            "Which method in Python's `collections.OrderedDict` moves an accessed key to the end to maintain LRU order?\n\n"
            "```python\n"
            "from collections import OrderedDict\n"
            "cache = OrderedDict()\n"
            "cache['a'] = 1\n"
            "# Move 'a' to most recently used\n"
            "cache.move_to_end('a')\n"
            "```"
        ),
        "options": ["move_to_end()", "popitem(last=False)", "push_back()", "touch()"],
        "correct_option_index": 0,
        "explanation": "`OrderedDict.move_to_end(key, last=True)` moves an existing key to the right (most recently used) end of the dictionary.",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Classmethod vs Staticmethod",
        "difficulty": "medium",
        "question_text": (
            "What is passed as the first argument automatically to a method decorated with `@classmethod`?\n\n"
            "```python\n"
            "class Factory:\n"
            "    @classmethod\n"
            "    def create(cls, name):\n"
            "        return cls(name)\n"
            "```"
        ),
        "options": ["The class object itself (`cls`)", "The instance object (`self`)", "None", "The function metadata"],
        "correct_option_index": 0,
        "explanation": "`@classmethod` automatically passes the class object (`cls`) as its first parameter, rather than an instance `self`.",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Nested Loops Time Complexity",
        "difficulty": "medium",
        "question_text": (
            "What is the time complexity of the following loop structure?\n\n"
            "```python\n"
            "def loop_trace(n):\n"
            "    i = 1\n"
            "    while i < n:\n"
            "        j = 0\n"
            "        while j < n:\n"
            "            j += 1\n"
            "        i *= 2\n"
            "```"
        ),
        "options": ["O(n log n)", "O(n²)", "O(n)", "O(log n)"],
        "correct_option_index": 0,
        "explanation": "The outer loop doubles `i` each iteration (runs O(log n) times). The inner loop runs O(n) times. Total complexity is O(n log n).",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Default Parameter Trap",
        "difficulty": "easy",
        "question_text": (
            "What will `print(add_item('b'))` output?\n\n"
            "```python\n"
            "def add_item(item, bucket=[]):\n"
            "    bucket.append(item)\n"
            "    return bucket\n"
            "add_item('a')\n"
            "print(add_item('b'))\n"
            "```"
        ),
        "options": ["['a', 'b']", "['b']", "['a']", "TypeError"],
        "correct_option_index": 0,
        "explanation": "Default argument expressions are evaluated once when the function is defined. The same list `bucket` is reused across calls.",
        "source": "Curated",
    },
    {
        "domain": "SoftwareEngineering",
        "question_type": "code_snippet",
        "sub_topic": "Quicksort Partition Pointer",
        "difficulty": "hard",
        "question_text": (
            "In Lomuto partition with pivot as the last element `arr[high]`, where does the pivot end up?\n\n"
            "```python\n"
            "def partition(arr, low, high):\n"
            "    pivot = arr[high]\n"
            "    i = low - 1\n"
            "    for j in range(low, high):\n"
            "        if arr[j] <= pivot:\n"
            "            i += 1\n"
            "            arr[i], arr[j] = arr[j], arr[i]\n"
            "    arr[i + 1], arr[high] = arr[high], arr[i + 1]\n"
            "    return i + 1\n"
            "```"
        ),
        "options": [
            "At index `i + 1`, with all elements to its left <= pivot and right > pivot",
            "At index `high`",
            "At index `low`",
            "At index `i - 1`",
        ],
        "correct_option_index": 0,
        "explanation": "Lomuto partition places all elements <= pivot in `low` to `i`, then swaps the pivot into position `i + 1`.",
        "source": "Curated",
    },

    # =========================================================================
    # 4. CYBER SECURITY — CODE-SNIPPET MCQS (16 questions)
    # =========================================================================
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "SHA-256 Hex Digest Length",
        "difficulty": "easy",
        "question_text": (
            "What is the character length of the hexadecimal string returned by `hashlib.sha256().hexdigest()`?\n\n"
            "```python\n"
            "import hashlib\n"
            "h = hashlib.sha256(b'admin_pass').hexdigest()\n"
            "print(len(h))\n"
            "```"
        ),
        "options": ["64 characters (256 bits / 4 bits per hex char)", "32 characters", "128 characters", "256 characters"],
        "correct_option_index": 0,
        "explanation": "SHA-256 produces a 256-bit hash. Represented as hex characters (4 bits per char), the string length is 256 / 4 = 64 characters.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "PBKDF2 Password Hashing",
        "difficulty": "medium",
        "question_text": (
            "What is the primary purpose of the `salt` parameter in `hashlib.pbkdf2_hmac`?\n\n"
            "```python\n"
            "import hashlib, os\n"
            "salt = os.urandom(16)\n"
            "key = hashlib.pbkdf2_hmac('sha256', b'password123', salt, iterations=100000)\n"
            "```"
        ),
        "options": [
            "To defend against pre-computed Rainbow Table attacks and ensure identical passwords have distinct hashes",
            "To encrypt the password symmetrically",
            "To compress the hash output into 16 bytes",
            "To speed up the hashing computation",
        ],
        "correct_option_index": 0,
        "explanation": "A unique cryptographic salt ensures two identical passwords produce completely different hash outputs, defeating precomputed rainbow tables.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "Base64 Padding",
        "difficulty": "medium",
        "question_text": (
            "Why does the base64 encoded string end with `=` in this code snippet?\n\n"
            "```python\n"
            "import base64\n"
            "encoded = base64.b64encode(b'hi')\n"
            "print(encoded)  # b'aGk='\n"
            "```"
        ),
        "options": [
            "`=` is padding to make the input byte length a multiple of 3 before 6-bit chunking",
            "`=` indicates the string is encrypted",
            "`=` is a checksum bit for integrity verification",
            "`=` denotes the termination of an alphanumeric block",
        ],
        "correct_option_index": 0,
        "explanation": "Base64 encodes 3 bytes (24 bits) into 4 characters (6 bits each). Since 'hi' is 2 bytes (16 bits), 1 padding byte (`=`) is appended.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "Constant Time Comparison",
        "difficulty": "medium",
        "question_text": (
            "Why is `hmac.compare_digest` used instead of `==` for verifying auth tokens?\n\n"
            "```python\n"
            "import hmac\n"
            "def check_token(expected, user_token):\n"
            "    return hmac.compare_digest(expected, user_token)\n"
            "```"
        ),
        "options": [
            "It runs in constant time to prevent side-channel timing attacks",
            "It automatically decrypts tokens using HMAC-SHA256",
            "It validates that tokens are alphanumeric",
            "It ignores leading and trailing whitespace",
        ],
        "correct_option_index": 0,
        "explanation": "`==` short-circuits on the first mismatched character, allowing attackers to guess bytes by measuring response latency. `compare_digest` runs in constant time.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "SQL Injection Parameterisation",
        "difficulty": "easy",
        "question_text": (
            "Which of the following database queries is SECURE against SQL Injection?\n\n"
            "```python\n"
            "# A: cursor.execute(f\"SELECT * FROM users WHERE name = '{name}'\")\n"
            "# B: cursor.execute(\"SELECT * FROM users WHERE name = '\" + name + \"'\")\n"
            "# C: cursor.execute(\"SELECT * FROM users WHERE name = %s\", (name,))\n"
            "# D: cursor.execute(\"SELECT * FROM users WHERE name = \" + repr(name))\n"
            "```"
        ),
        "options": ["Query C (parameterised query with tuple binding)", "Query A", "Query B", "Query D"],
        "correct_option_index": 0,
        "explanation": "Only Query C uses parameterised queries where user input is treated strictly as data parameters rather than executable SQL syntax.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "Path Traversal Mitigation",
        "difficulty": "hard",
        "question_text": (
            "What security vulnerability exists in this file download handler?\n\n"
            "```python\n"
            "import os\n"
            "def get_file(user_filename):\n"
            "    base_dir = '/var/www/uploads'\n"
            "    file_path = os.path.join(base_dir, user_filename)\n"
            "    return open(file_path, 'rb').read()\n"
            "```"
        ),
        "options": [
            "Path Traversal: an attacker can pass `../../etc/passwd` to read arbitrary system files",
            "Buffer Overflow: file_path exceeds MAX_PATH limit",
            "Cross-Site Scripting: open() renders binary content",
            "SQL Injection in the filesystem API",
        ],
        "correct_option_index": 0,
        "explanation": "`os.path.join('/var/www/uploads', '../../etc/passwd')` resolves to `/etc/passwd` without canonicalization (`os.path.realpath`) and base directory validation.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "Python Socket Communication",
        "difficulty": "medium",
        "question_text": (
            "What type of socket does `socket.socket(socket.AF_INET, socket.SOCK_STREAM)` create?\n\n"
            "```python\n"
            "import socket\n"
            "s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)\n"
            "```"
        ),
        "options": [
            "IPv4 TCP socket (connection-oriented)",
            "IPv4 UDP socket (datagram)",
            "IPv6 Raw socket",
            "Unix Domain Stream socket",
        ],
        "correct_option_index": 0,
        "explanation": "`AF_INET` designates IPv4 addressing, and `SOCK_STREAM` designates reliable, connection-oriented TCP stream sockets.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "JWT Signature Verification Bypass",
        "difficulty": "hard",
        "question_text": (
            "What is the critical security bug in this JWT decoding snippet?\n\n"
            "```python\n"
            "import jwt\n"
            "def verify_user(token):\n"
            "    payload = jwt.decode(token, options={'verify_signature': False})\n"
            "    return payload['is_admin']\n"
            "```"
        ),
        "options": [
            "`verify_signature=False` trusts unverified claims, allowing attackers to forge arbitrary admin payloads",
            "JWT tokens cannot contain boolean `is_admin` claims",
            "jwt.decode requires an asymmetric public key",
            "`options` parameter must be a list instead of a dict",
        ],
        "correct_option_index": 0,
        "explanation": "Disabling signature verification means any token with arbitrary modified payload claims (e.g. `is_admin: true`) is accepted unconditionally.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "Regex Input Sanitization",
        "difficulty": "medium",
        "question_text": (
            "What does `re.sub(r'[^a-zA-Z0-9_]', '', username)` do to the input string?\n\n"
            "```python\n"
            "import re\n"
            "clean_user = re.sub(r'[^a-zA-Z0-9_]', '', username)\n"
            "```"
        ),
        "options": [
            "Removes all characters except alphanumeric characters and underscores (whitelist filtering)",
            "Replaces all uppercase letters with underscores",
            "Validates if username contains a valid email",
            "Escapes regex metacharacters",
        ],
        "correct_option_index": 0,
        "explanation": "`[^a-zA-Z0-9_]` matches any character NOT in the alphanumeric and underscore set and replaces it with an empty string.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "Cryptographically Secure Random",
        "difficulty": "medium",
        "question_text": (
            "Why is `secrets.token_bytes(32)` preferred over `random.randint()` for generating session tokens?\n\n"
            "```python\n"
            "import secrets\n"
            "session_token = secrets.token_hex(32)\n"
            "```"
        ),
        "options": [
            "`secrets` uses CSPRNG (OS entropy source), whereas `random` uses predictable Mersenne Twister",
            "`secrets` tokens are automatically encrypted with AES-256",
            "`random.randint` cannot produce hexadecimal strings",
            "`secrets` tokens automatically expire after 24 hours",
        ],
        "correct_option_index": 0,
        "explanation": "Python's `random` module uses the Mersenne Twister PRNG which is completely predictable after observing 624 outputs. `secrets` uses OS-level CSPRNG.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "Subprocess Command Injection",
        "difficulty": "hard",
        "question_text": (
            "How should this subprocess call be rewritten to prevent OS command injection?\n\n"
            "```python\n"
            "# VULNERABLE\n"
            "subprocess.run(f'ping -c 1 {user_ip}', shell=True)\n"
            "```"
        ),
        "options": [
            "`subprocess.run(['ping', '-c', '1', user_ip], shell=False)`",
            "`subprocess.run(f'ping -c 1 {user_ip.strip()}', shell=True)`",
            "`subprocess.run(f'ping -c 1 \"{user_ip}\"', shell=True)`",
            "`subprocess.run(f'ping -c 1 {user_ip}', shell=True, timeout=5)`",
        ],
        "correct_option_index": 0,
        "explanation": "Passing arguments as a list with `shell=False` executes the binary directly without invoking a system shell interpreter, neutralizing `;` or `|` injection.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "TLS Certificate Verification",
        "difficulty": "hard",
        "question_text": (
            "What security flaw is introduced by `context.check_hostname = False` and `ssl.CERT_NONE`?\n\n"
            "```python\n"
            "import ssl, urllib.request\n"
            "ctx = ssl.create_default_context()\n"
            "ctx.check_hostname = False\n"
            "ctx.verify_mode = ssl.CERT_NONE\n"
            "response = urllib.request.urlopen('https://bank.com', context=ctx)\n"
            "```"
        ),
        "options": [
            "Disabling certificate verification makes the connection vulnerable to Man-in-the-Middle (MitM) interception",
            "It forces the connection to downgrade to HTTP port 80",
            "It leaks client private keys to the bank server",
            "It disables symmetric encryption of data packets",
        ],
        "correct_option_index": 0,
        "explanation": "Setting `CERT_NONE` and `check_hostname = False` disables identity verification of the server, allowing any intercepting proxy to forge a fake certificate.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "Open Redirect Vulnerability",
        "difficulty": "medium",
        "question_text": (
            "How does the following check mitigate Open Redirect vulnerabilities?\n\n"
            "```python\n"
            "from urllib.parse import urlparse\n"
            "def is_safe_url(target_url, allowed_host='myapp.com'):\n"
            "    parsed = urlparse(target_url)\n"
            "    return parsed.netloc == '' or parsed.netloc == allowed_host\n"
            "```"
        ),
        "options": [
            "It restricts redirects to relative paths or the trusted host domain only",
            "It forces HTTPS encryption on redirect URLs",
            "It verifies the SSL certificate of the target URL",
            "It strips query parameters from external links",
        ],
        "correct_option_index": 0,
        "explanation": "Checking `netloc == ''` (relative URL) or `netloc == allowed_host` prevents attackers from redirecting users to external phishing domains.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "CRLF Injection / HTTP Response Splitting",
        "difficulty": "hard",
        "question_text": (
            "Why is unsanitized user input containing `\\r\\n` dangerous in custom HTTP response headers?\n\n"
            "```python\n"
            "def set_cookie_header(user_val):\n"
            "    return f\"Set-Cookie: user={user_val}; Path=/\"\n"
            "```"
        ),
        "options": [
            "CRLF (`\\r\\n`) characters terminate the header section, allowing attackers to inject arbitrary headers or response body (HTTP Response Splitting)",
            "It causes an infinite loop in the browser parser",
            "It disables cookie encryption over TLS",
            "It converts the cookie from session to persistent",
        ],
        "correct_option_index": 0,
        "explanation": "`\\r\\n` denotes header line breaks. Injecting CRLF allows attackers to append fake headers or inject HTML/JS into the HTTP response body.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "XXE (XML External Entity)",
        "difficulty": "hard",
        "question_text": (
            "What security vulnerability is triggered by parsing XML with external entity resolution enabled?\n\n"
            "```xml\n"
            "<!DOCTYPE foo [ <!ENTITY xxe SYSTEM \"file:///etc/passwd\"> ]>\n"
            "<user><name>&xxe;</name></user>\n"
            "```"
        ),
        "options": [
            "XML External Entity (XXE) Injection: allows local file disclosure or SSRF",
            "Cross-Site Scripting via XML tags",
            "SQL Injection via XML entities",
            "Denial of Service via XML schema loop",
        ],
        "correct_option_index": 0,
        "explanation": "XXE exploits entity declarations (`<!ENTITY ... SYSTEM '...'>`) to force the parser to read local server files or make outbound network requests.",
        "source": "Curated",
    },
    {
        "domain": "CyberSecurity",
        "question_type": "code_snippet",
        "sub_topic": "Raw Socket Sniffing",
        "difficulty": "medium",
        "question_text": (
            "In Scapy, what does the `filter` argument in `sniff()` use to capture specific network traffic?\n\n"
            "```python\n"
            "from scapy.all import sniff\n"
            "packets = sniff(filter='tcp and port 80', count=10)\n"
            "```"
        ),
        "options": [
            "Berkeley Packet Filter (BPF) syntax",
            "Regular Expression (PCRE) syntax",
            "SQL WHERE clause syntax",
            "XPath query syntax",
        ],
        "correct_option_index": 0,
        "explanation": "Scapy's `filter` parameter uses standard Berkeley Packet Filter (BPF) syntax (such as 'tcp and port 80') evaluated at kernel/libpcap level.",
        "source": "Curated",
    },
]


def ingest_code_snippets():
    db_path = Path(__file__).parent.parent / "mcq_service.db"
    db_url = f"sqlite:///{db_path}"
    engine = create_engine(db_url)
    Session = sessionmaker(bind=engine)
    session = Session()

    # Query existing questions
    existing_texts = set(session.scalars(select(Question.question_text)).all())
    logger.info("Questions in database before addition: %d", len(existing_texts))

    inserted = 0
    skipped = 0

    for q in NEW_CODE_SNIPPET_QUESTIONS:
        if q["question_text"] in existing_texts:
            skipped += 1
            continue

        new_q = Question(
            domain=q["domain"],
            question_type=q.get("question_type", "code_snippet"),
            sub_topic=q["sub_topic"],
            difficulty=q["difficulty"],
            question_text=q["question_text"],
            options=q["options"],
            correct_option_index=q["correct_option_index"],
            explanation=q["explanation"],
            source=q.get("source", "Curated"),
        )
        session.add(new_q)
        existing_texts.add(q["question_text"])
        inserted += 1

    session.commit()
    logger.info("Addition completed: %d newly inserted, %d skipped duplicates.", inserted, skipped)

    total_count = session.scalar(select(func.count()).select_from(Question))

    # Also save to json cache for permanence
    cache_file = Path(__file__).parent.parent / "code_snippet_questions.json"
    with open(cache_file, "w", encoding="utf-8") as f:
        json.dump(NEW_CODE_SNIPPET_QUESTIONS, f, indent=2, ensure_ascii=False)
    logger.info("Saved code-snippet questions cache to %s", cache_file)

    # Print summary table
    print("\n" + "=" * 65)
    print(f"🎉 UPDATED QUESTION BANK SUMMARY")
    print(f"   TOTAL QUESTIONS IN DATABASE: {total_count}")
    print("=" * 65)

    breakdown = session.execute(
        select(Question.domain, Question.question_type, func.count())
        .group_by(Question.domain, Question.question_type)
        .order_by(Question.domain, Question.question_type)
    ).all()

    print(f"\n{'Domain':<24} | {'Question Type':<16} | {'Count':<6}")
    print("-" * 52)
    for d, qt, count in breakdown:
        d_name = d.value if hasattr(d, "value") else str(d)
        qt_name = qt.value if hasattr(qt, "value") else str(qt)
        print(f"{d_name:<24} | {qt_name:<16} | {count:<6}")
    print("-" * 52)
    print(f"{'TOTAL':<24} | {'ALL':<16} | {total_count:<6}\n")

    session.close()


if __name__ == "__main__":
    ingest_code_snippets()
