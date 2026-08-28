# 🔁 LeetCode Problem 25 – Reverse Nodes in k-Group

## 📌 Problem Description

Given the head of a linked list, reverse the nodes of the list `k` at a time and return the modified list.

If the number of remaining nodes is less than `k`, leave them unchanged.

You must not change the values inside the nodes. Only the nodes themselves should be rearranged.

### Example

**Input:**

```text
head = [1,2,3,4,5], k = 2
```

**Output:**

```text
[2,1,4,3,5]
```

### Explanation

The linked list is divided into groups of `k` nodes:

```text
1 → 2 → 3 → 4 → 5
```

After reversing every group of 2 nodes:

```text
2 → 1 → 4 → 3 → 5
```

The last node remains unchanged because fewer than `k` nodes are left.

## 💡 Approach

1. Use a dummy node before the head.
2. Check whether `k` nodes are available.
3. Reverse the nodes in the current group.
4. Connect the reversed group to the previous part of the linked list.
5. Move to the next group and repeat.
6. If fewer than `k` nodes remain, leave them unchanged.

## ⏱️ Complexity

* **Time Complexity:** `O(n)`
* **Space Complexity:** `O(1)`

## 🛠️ Language

* Python

## 🏷️ Topics

`Linked List` `Recursion`

## 🚀 LeetCode

**Problem Number:** 25
**Problem Name:** Reverse Nodes in k-Group

## Author
T.Nandhini
