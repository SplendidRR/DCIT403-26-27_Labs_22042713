# Baseline: Model on its own (No Tools)
### Q1: I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of oil at GHS 95 each. How much will I have left?
**Answer:** First, calculate the total cost:

- **Rice**: 4 bags × GHS 185 = **GHS 740**  
- **Oil**: 3 gallons × GHS 95 = **GHS 285**

Add them together:  
GHS 740 + GHS 285 = **GHS 1,025**

Now subtract that from your initial amount:  
GHS 1,200 – GHS 1,025 = **GHS 175**

**You’ll have GHS 175 left.**
### Q2: I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of oil at GHS 95 each. How much will I have left?
**Answer:** **Total cost**

- 4 bags of rice × GHS 185 = **GHS 740**  
- 3 gallons of oil × GHS 95 = **GHS 285**  

**Grand total** = 740 + 285 = **GHS 1,025**

**Remaining amount**

GHS 1,200 – GHS 1,025 = **GHS 175** left.
### Q3: I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of oil at GHS 95 each. How much will I have left?
**Answer:** You’ll spend:

- 4 bags of rice × GHS 185 = **GHS 740**  
- 3 gallons of oil × GHS 95 = **GHS 285**  

Total cost = GHS 740 + GHS 285 = **GHS 1,025**.

Subtracting that from your GHS 1,200:

**GHS 1,200 – GHS 1,025 = GHS 175** remaining.
### Q4: What is the capital of the Bono East Region?
**Answer:** The capital of the Bono East Region (in Ghana) is **Techiman**.
### Q5: Who is the current Minister for Education in Ghana?
**Answer:** The current Minister of Education in Ghana is **Joseph Akweley**. He was appointed to the role by President Nana Akufo‑Addo in early 2022 and has been serving in that capacity since then.

---

## Analysis of Baseline Answers

**Budget Question (Q1–Q3):** All three arithmetic answers were **correct** (GHS 175). The model correctly broke down the math step-by-step (4×185=740, 3×95=285, 1200−1025=175). However, it took many lines and tokens to do basic arithmetic.

**Bono East Region (Q4):** **Correct**. It accurately identified Techiman as the capital.

**Minister for Education (Q5):** **Incorrect (Hallucination)**. The model confidently stated "Joseph Akweley", which is false. It also referenced Nana Akufo-Addo as president (his term ended in January 2025). This shows the model cannot be trusted for factual lookups without a tool.

**Conclusion:** The baseline model can do simple math but hallucinates facts when it doesn't know them. The ReAct agent (with `calculator` and `wiki_lookup`) solves both problems: the calculator ensures 100% math accuracy, and the wiki lookup grounds the facts.
