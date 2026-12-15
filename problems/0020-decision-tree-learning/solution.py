import math
from collections import Counter

def calculate_entropy(labels: list) -> float:
    """Calculate the entropy of a list of labels."""
    n_samples = len(labels)
    label_counts = Counter(labels)
    entropy = 0.0

    for label, count in label_counts.items():
        prob = count / n_samples
        entropy -= prob * math.log2(prob)

    return entropy

def calculate_information_gain(examples: list[dict], attr: str, target_attr: str) -> float:
    """Calculate the information gain of splitting on attr."""
    n_samples = len(examples)
    
    all_labels = [example[target_attr] for example in examples]
    base_entropy = calculate_entropy(all_labels)

    grouped_labels = {}
    
    for example in examples:
        attr_val = example[attr]
        target_val = example[target_attr]

        if attr_val not in grouped_labels:
            grouped_labels[attr_val] = []

        grouped_labels[attr_val].append(target_val)

    weighted_entropy = 0.0
    for labels in grouped_labels.values():
        weight = len(labels) / n_samples
        weighted_entropy += weight * calculate_entropy(labels)

    return base_entropy - weighted_entropy

def majority_class(examples: list[dict], target_attr: str) -> str:
    """Return the majority class. Break ties alphabetically."""
    all_labels = [example[target_attr] for example in examples]    
    counts = Counter(all_labels)
    sorted_custom = sorted(counts.items(), key=lambda x: (-x[1], x[0]))

    return sorted_custom[0][0]

def learn_decision_tree(examples: list[dict], attributes: list[str], target_attr: str) -> dict:
    """Build a decision tree using the ID3 algorithm."""
    all_labels = [example[target_attr] for example in examples]
    if len(set(all_labels)) == 1:
        return all_labels[0]

    if not attributes:
        return majority_class(examples, target_attr)

    best_attr = None
    best_info_gain = -1.0

    for attr in attributes:
        info_gain = calculate_information_gain(examples, attr, target_attr)

        if info_gain > best_info_gain:
            best_attr = attr
            best_info_gain = info_gain
    
    tree = {best_attr: {}}
    remain_attr = [attr for attr in attributes if attr != best_attr]

    unique_values = sorted(set(example[best_attr] for example in examples))

    for val in unique_values:
        subset = [example for example in examples if example[best_attr] == val]

        if len(subset) == 0:
            tree[best_attr][val] = majority_class(examples, target_attr)
        else:
            tree[best_attr][val] = learn_decision_tree(subset, remain_attr, target_attr)

    return tree
    
