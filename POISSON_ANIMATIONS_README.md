# Poisson Distribution Animations

This folder contains two Python scripts that explain Poisson's law at different levels of complexity.

## 📚 Files Overview

### 1. **poisson_basics_animation.py** (Fundamental Explanation)
**Purpose**: Explains WHY the Poisson distribution emerges from first principles

**Key Concepts**:
- **Binomial → Poisson Limit**: Shows how dividing time into many small intervals (n → ∞) with small probability (p → 0) converges to Poisson
- **Spatial Poisson**: Raindrops falling randomly on a surface
- **Temporal Poisson**: Events (phone calls, website clicks) arriving over time
- **Real-world examples**: Call center, radioactive decay, typos per page

**Generated Files**:
- `poisson_basics_explained.png` - Comprehensive 6-panel overview
- `poisson_raindrops.png` - Spatial distribution visualization
- `binomial_to_poisson.gif` - Mathematical derivation animation
- `poisson_timeline.gif` - Events arriving over time

**Run**:
```bash
python poisson_basics_animation.py
```

---

### 2. **poisson_law_animation.py** (Chromatography Application)
**Purpose**: Shows how Poisson's law applies to chromatography (Pasti et al. 2005)

**Key Concepts**:
- **Compound Poisson Process**: Number of adsorption events follows Poisson(λ)
- **Random Jumps**: Each event causes a random delay τ
- **Total Retention Time**: Sum of all delays → Gamma distribution
- **Connection to Lévy Processes**: Links to the Pasti 2005 paper

**Generated Files**:
- `poisson_law_summary.png` - 4-panel chromatography explanation
- `poisson_law_animation.gif` - Animated molecule trajectories

**Run**:
```bash
python poisson_law_animation.py
```

---

## 🎯 Which Script to Use?

### Use `poisson_basics_animation.py` when:
- You need a **general introduction** to Poisson distribution
- Teaching fundamental probability concepts
- Explaining WHY Poisson emerges (mathematical derivation)
- Want everyday examples (phone calls, raindrops)

### Use `poisson_law_animation.py` when:
- You need the **chromatography-specific** application
- Explaining the Pasti 2005 paper
- Teaching compound Poisson processes
- Demonstrating Lévy process theory

---

## 📊 Visualization Summary

### Basics Script Outputs

1. **poisson_basics_explained.png**
   - Panel 1: What is Poisson? (definition)
   - Panel 2: PMF for different λ values
   - Panel 3: Mean = Variance = λ property
   - Panel 4: Simulation vs theory
   - Panel 5: Binomial approximation
   - Panel 6: Real-world example (call center)

2. **poisson_raindrops.png**
   - 6 panels showing random raindrops
   - Different λ values (3, 5, 10, 15, 20, 30)
   - Demonstrates spatial Poisson process

3. **binomial_to_poisson.gif** (animated)
   - Shows Binomial(n, p) → Poisson(λ) as n increases
   - Keeps λ = n×p constant
   - Displays convergence error

4. **poisson_timeline.gif** (animated)
   - Events arriving over time (10 seconds)
   - Counts per interval
   - Empirical vs theoretical distribution

### Chromatography Script Outputs

1. **poisson_law_summary.png**
   - Panel 1: Poisson distribution of events
   - Panel 2: Empirical verification
   - Panel 3: Molecule trajectories
   - Panel 4: Retention time (Gamma) distribution

2. **poisson_law_animation.gif** (animated)
   - Molecules appearing one by one
   - Each experiences Poisson(λ) events
   - Individual trajectories with jumps
   - Building retention time distribution

---

## 🔑 Key Mathematical Insights

### Poisson Distribution
```
P(X = k) = (λᵏ × e⁻λ) / k!
```

**Properties**:
- Mean = λ
- Variance = λ
- Describes count of rare events

### Binomial to Poisson Limit
When n → ∞, p → 0, with λ = np constant:
```
Binomial(n, p) → Poisson(λ)
```

This is WHY Poisson emerges!

### Compound Poisson (Chromatography)
```
Total time = τ₁ + τ₂ + ... + τₙ
```
where:
- n ~ Poisson(λ) (number of events)
- τᵢ ~ Exponential(1/τ̄) (each delay)

Result: Gamma distribution!

---

## 📖 References

1. **Pasti et al. 2005**  
   "Single-Molecule Observation and Chromatography Unified by Lévy Process Representation"  
   *Analytical Chemistry* 77(8), 2524-2535

2. **Classic Probability Theory**
   - Poisson distribution as limit of binomial
   - Compound Poisson processes
   - Spatial and temporal point processes

---

## 💡 Teaching Tips

### For Beginners:
1. Start with `poisson_basics_explained.png` (static, comprehensive)
2. Show `poisson_raindrops.png` (intuitive spatial example)
3. Play `poisson_timeline.gif` (dynamic temporal example)

### For Advanced Students:
1. Show `binomial_to_poisson.gif` (mathematical foundation)
2. Transition to `poisson_law_summary.png` (chromatography application)
3. Discuss Lévy process framework

### Interactive Session:
Run the scripts live and pause at key frames to discuss!

---

## 🛠️ Customization

Both scripts can be easily modified:

### Change λ value:
```python
animator = PoissonBasicsAnimation(lambda_rate=10)  # default is 5
```

### Adjust animation speed:
```python
anim.save(filename, writer=writer, fps=3)  # slower
anim.save(filename, writer=writer, fps=10)  # faster
```

### Modify number of molecules:
```python
animator = PoissonProcessAnimation(lambda_rate=10, n_molecules=5000)
```

---

## 📝 Notes

- **Animation generation** takes 1-5 minutes depending on complexity
- **Static images** generate in seconds
- All visualizations use matplotlib with high DPI (300) for publication quality
- Random seed is set for reproducibility where needed

---

## ✅ Quick Start

```bash
# Generate all visualizations at once
cd study
python poisson_basics_animation.py      # Basics (4 files)
python poisson_law_animation.py         # Chromatography (2 files)
```

Total files generated: **6 images/animations** explaining Poisson's law!
