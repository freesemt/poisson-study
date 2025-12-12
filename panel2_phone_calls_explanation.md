# Panel 2: Poisson Distribution Curves Explained Using Phone Calls

This document explains the four Poisson distribution curves (λ = 1, 3, 5, 10) from Panel 2 of the `create_simple_static_explanation()` function using phone calls as a concrete example.

---

## Overview

Panel 2 shows how the shape of the Poisson distribution changes as the rate parameter λ increases. Each curve represents a different phone call scenario.

---

## The Four Curves

### 🔴 Curve 1: λ = 1 (Quiet Personal Phone)

**Scenario**: A personal cell phone with light usage

**Average**: 1 call per hour

**Most Likely Outcomes**:
- **0 calls** (37% chance) - "phone stays quiet most hours"
- **1 call** (37% chance) - "occasionally one call"
- **2 calls** (18% chance) - "rarely two calls"
- **3+ calls** (very rare, <8%)

**Distribution Shape**: Very right-skewed, mostly stays near zero

**What this means**: Your phone is mostly quiet. When you check hourly, you'll often find no calls or just one. Getting multiple calls in an hour is unusual.

---

### 🟠 Curve 2: λ = 3 (Small Office Line)

**Scenario**: A small business office landline

**Average**: 3 calls per hour

**Most Likely Outcomes**:
- **Peak around 2-4 calls** (most common range)
- **0-1 calls**: Happens during quieter hours
- **5-6 calls**: Occurs during busier periods
- **7+ calls**: Rare but possible

**Distribution Shape**: Still skewed right, but spreading out more

**What this means**: There's more activity and variability. Most hours you'll get a few calls, but the exact number bounces around quite a bit.

---

### 🟢 Curve 3: λ = 5 (Busy Help Desk)

**Scenario**: A customer support help desk

**Average**: 5 calls per hour

**Most Likely Outcomes**:
- **3-7 calls per hour** are all reasonably common
- **Less than 2 calls**: Unusual (slow day)
- **More than 9 calls**: Unusual (spike in problems)

**Distribution Shape**: More symmetric, bell-shaped appearance emerging

**What this means**: The distribution is becoming more predictable. While there's still variation, extreme values (very few or very many calls) become rare.

---

### 🔵 Curve 4: λ = 10 (High-Volume Call Center)

**Scenario**: A major customer service center or emergency hotline

**Average**: 10 calls per hour

**Most Likely Outcomes**:
- **7-13 calls per hour** are typical
- **Fewer than 5 calls**: Very rare
- **More than 16 calls**: Very rare

**Distribution Shape**: Very symmetric, almost looks like a normal distribution

**What this means**: High-volume operations are more stable and predictable. The call count stays close to the average with less relative variation.

---

## Key Insight

**As the call rate (λ) increases, the distribution becomes more symmetric and predictable.**

- **Low-rate lines** (λ = 1): "Bursty" and unpredictable - might get 0 or 3 calls with similar probability
- **High-rate lines** (λ = 10): Stable and centered around their average - values cluster tightly around the mean

This is a general property of Poisson distributions: they approximate the Normal distribution as λ grows large.

---

## Mathematical Note

All four curves follow the same formula:

```
P(X = k) = (λᵏ × e⁻λ) / k!
```

Where:
- **λ** = average rate (1, 3, 5, or 10 calls/hour)
- **k** = number of calls in a given hour
- **P(X = k)** = probability of getting exactly k calls

The different shapes emerge purely from changing the value of λ!

---

## Practical Applications

Understanding these curves helps with:
- **Staffing decisions**: How many operators do you need for different call volumes?
- **Capacity planning**: What's the probability of getting overwhelmed (e.g., >15 calls/hour)?
- **Service level agreements**: What response times can you promise given your call rate?
- **Anomaly detection**: Is getting 0 calls in an hour normal or a sign of system failure?

---

*Generated for the poisson-study project*  
*Date: December 12, 2025*
