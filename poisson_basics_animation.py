"""
Animation: Why Poisson's Law? (Fundamental Explanation)

Shows the fundamental reason why Poisson distribution emerges:
- Random events occurring at a constant average rate
- Connection between Binomial and Poisson distributions
- Visual demonstrations with everyday examples

Key insight: Divide time into many small intervals, each with small probability p.
As intervals → ∞ and p → 0 (keeping λ = np constant), Binomial → Poisson!
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from scipy.stats import poisson, binom
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle, Circle


class PoissonBasicsAnimation:
    """
    Explain why Poisson distribution emerges from first principles.
    
    Shows three scenarios:
    1. Binomial to Poisson limit (mathematical derivation)
    2. Raindrops falling (visual demonstration)
    3. Events over time (temporal demonstration)
    """
    
    def __init__(self, lambda_rate=5):
        """
        Parameters
        ----------
        lambda_rate : float
            Average number of events per unit time/area
        """
        self.lambda_rate = lambda_rate
        self.fig = plt.figure(figsize=(16, 10))
        
    def create_binomial_to_poisson_animation(self, filename='binomial_to_poisson.gif'):
        """
        Animation showing Binomial → Poisson as n → ∞, p → 0
        
        Key: When n×p = λ (constant), Binomial(n,p) → Poisson(λ)
        """
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        lambda_val = self.lambda_rate
        n_values = [10, 20, 50, 100, 200, 500, 1000, 5000]
        
        def update(frame):
            n = n_values[min(frame, len(n_values)-1)]
            p = lambda_val / n  # Keep λ = n×p constant
            
            for ax in axes.flat:
                ax.clear()
            
            # Panel 1: Current Binomial vs Poisson
            ax1 = axes[0, 0]
            k_vals = np.arange(0, min(int(lambda_val * 3), n+1))
            
            binom_pmf = binom.pmf(k_vals, n, p)
            poisson_pmf = poisson.pmf(k_vals, lambda_val)
            
            width = 0.35
            ax1.bar(k_vals - width/2, binom_pmf, width, label=f'Binomial(n={n}, p={p:.4f})',
                   color='steelblue', alpha=0.7, edgecolor='black')
            ax1.bar(k_vals + width/2, poisson_pmf, width, label=f'Poisson(λ={lambda_val})',
                   color='orange', alpha=0.7, edgecolor='black')
            
            ax1.set_xlabel('Number of events (k)', fontsize=11)
            ax1.set_ylabel('Probability P(X = k)', fontsize=11)
            ax1.set_title('Binomial Converges to Poisson', fontsize=12, fontweight='bold')
            ax1.legend(fontsize=10)
            ax1.grid(True, alpha=0.3)
            
            # Panel 2: Formula explanation
            ax2 = axes[0, 1]
            ax2.axis('off')
            
            formula_text = f"""
POISSON AS LIMIT OF BINOMIAL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Current state:
  n = {n:,} trials
  p = {p:.6f} probability
  λ = n×p = {n*p:.2f} (constant)

Binomial: P(X = k) = (n choose k) × p^k × (1-p)^(n-k)

As n → ∞ and p → 0 with λ = np constant:

Poisson: P(X = k) = (λ^k × e^(-λ)) / k!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Why does this happen?
• Divide time into many (n) small intervals
• Each interval has small probability (p)
• Total expected events λ = n×p stays fixed
• As intervals get smaller → continuous time
            """
            
            ax2.text(0.05, 0.95, formula_text, transform=ax2.transAxes,
                    verticalalignment='top', fontfamily='monospace',
                    fontsize=9, bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.9))
            
            # Panel 3: Mean and Variance comparison
            ax3 = axes[1, 0]
            
            binom_mean = n * p
            binom_var = n * p * (1 - p)
            poisson_mean = lambda_val
            poisson_var = lambda_val
            
            metrics = ['Mean', 'Variance']
            binom_vals = [binom_mean, binom_var]
            poisson_vals = [poisson_mean, poisson_var]
            
            x = np.arange(len(metrics))
            width = 0.35
            
            ax3.bar(x - width/2, binom_vals, width, label=f'Binomial', 
                   color='steelblue', alpha=0.7)
            ax3.bar(x + width/2, poisson_vals, width, label=f'Poisson',
                   color='orange', alpha=0.7)
            
            ax3.set_ylabel('Value', fontsize=11)
            ax3.set_title('Mean and Variance Comparison', fontsize=12, fontweight='bold')
            ax3.set_xticks(x)
            ax3.set_xticklabels(metrics)
            ax3.legend(fontsize=10)
            ax3.grid(True, alpha=0.3, axis='y')
            
            # Add text annotations
            for i, (bv, pv) in enumerate(zip(binom_vals, poisson_vals)):
                diff = abs(bv - pv)
                ax3.text(i, max(bv, pv) * 1.1, f'Δ = {diff:.4f}', 
                        ha='center', fontsize=9)
            
            # Panel 4: Error visualization
            ax4 = axes[1, 1]
            
            # Calculate total variation distance
            tvd = 0.5 * np.sum(np.abs(binom_pmf - poisson_pmf))
            
            all_n = np.array([10, 20, 50, 100, 200, 500, 1000, 5000, 10000])
            all_tvd = []
            for n_val in all_n:
                p_val = lambda_val / n_val
                k_range = np.arange(0, min(int(lambda_val * 3), n_val+1))
                b_pmf = binom.pmf(k_range, n_val, p_val)
                p_pmf = poisson.pmf(k_range, lambda_val)
                all_tvd.append(0.5 * np.sum(np.abs(b_pmf - p_pmf)))
            
            ax4.loglog(all_n, all_tvd, 'o-', linewidth=2, markersize=8, color='green')
            ax4.loglog(n, tvd, 'ro', markersize=15, label=f'Current n={n}')
            
            ax4.set_xlabel('Number of intervals (n)', fontsize=11)
            ax4.set_ylabel('Total Variation Distance', fontsize=11)
            ax4.set_title('Convergence Rate (Error vs n)', fontsize=12, fontweight='bold')
            ax4.legend(fontsize=10)
            ax4.grid(True, alpha=0.3, which='both')
            
            plt.suptitle(f'Why Poisson? Limit of Binomial Distribution (Frame {frame+1}/{len(n_values)})',
                        fontsize=14, fontweight='bold')
            plt.tight_layout()
        
        anim = FuncAnimation(fig, update, frames=len(n_values), 
                           interval=1500, repeat=True)
        
        print(f"Saving Binomial→Poisson animation to {filename}...")
        writer = PillowWriter(fps=1)
        anim.save(filename, writer=writer)
        print("Done!")
        
        return anim
    
    def create_raindrops_visualization(self, filename='poisson_raindrops.png'):
        """
        Static figure: Raindrops falling on a surface.
        
        Shows why spatial Poisson process emerges when:
        - Drops fall randomly
        - Average rate is constant
        - Independence
        """
        fig, axes = plt.subplots(2, 3, figsize=(15, 10))
        
        np.random.seed(42)
        
        # Different average rates (raindrops per unit area)
        lambda_values = [3, 5, 10, 15, 20, 30]
        
        for idx, lam in enumerate(lambda_values):
            ax = axes[idx // 3, idx % 3]
            
            # Generate random raindrops (Poisson point process)
            n_drops = poisson.rvs(lam)
            
            # Random positions
            x_pos = np.random.uniform(0, 1, n_drops)
            y_pos = np.random.uniform(0, 1, n_drops)
            
            # Plot raindrops
            ax.scatter(x_pos, y_pos, s=100, c='blue', alpha=0.6, edgecolors='darkblue')
            
            # Draw grid for counting
            grid_size = 5
            for i in range(grid_size + 1):
                ax.axhline(i/grid_size, color='gray', linestyle='--', alpha=0.3, linewidth=0.5)
                ax.axvline(i/grid_size, color='gray', linestyle='--', alpha=0.3, linewidth=0.5)
            
            ax.set_xlim(0, 1)
            ax.set_ylim(0, 1)
            ax.set_aspect('equal')
            ax.set_title(f'λ = {lam}: Observed {n_drops} drops', fontsize=11, fontweight='bold')
            ax.set_xlabel('x')
            ax.set_ylabel('y')
        
        plt.suptitle('Poisson Process: Random Raindrops\n' + 
                    'Each square receives Poisson(λ) drops on average',
                    fontsize=14, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Raindrops visualization saved: {filename}")
        plt.show()
        
        return fig
    
    def create_events_over_time_animation(self, filename='poisson_timeline.gif'):
        """
        Animation: Events arriving over time.
        
        Shows temporal Poisson process with arriving "customers" or "calls"
        """
        fig, axes = plt.subplots(3, 1, figsize=(14, 10))
        
        lambda_rate = 5  # events per second
        total_time = 10  # seconds
        n_intervals = 100  # for visualization
        dt = total_time / n_intervals
        
        # Generate event times using exponential inter-arrival times
        np.random.seed(42)
        inter_arrival = np.random.exponential(1/lambda_rate, size=100)
        event_times = np.cumsum(inter_arrival)
        event_times = event_times[event_times < total_time]
        
        def update(frame):
            current_time = frame * dt
            
            for ax in axes:
                ax.clear()
            
            # Panel 1: Timeline with events
            ax1 = axes[0]
            ax1.set_xlim(0, total_time)
            ax1.set_ylim(0, 1)
            
            # Draw timeline
            ax1.plot([0, total_time], [0.5, 0.5], 'k-', linewidth=3)
            
            # Draw events that have occurred
            occurred = event_times[event_times <= current_time]
            ax1.scatter(occurred, np.ones_like(occurred) * 0.5, 
                       s=200, c='red', zorder=10, edgecolors='darkred', linewidths=2)
            
            # Draw current time marker
            ax1.axvline(current_time, color='blue', linestyle='--', linewidth=2, 
                       label=f't = {current_time:.1f}s')
            
            # Draw future events (faded)
            future = event_times[event_times > current_time]
            ax1.scatter(future, np.ones_like(future) * 0.5,
                       s=100, c='gray', alpha=0.3, zorder=5)
            
            ax1.set_xlabel('Time (seconds)', fontsize=11)
            ax1.set_title(f'Events Arriving Over Time: {len(occurred)} events so far', 
                         fontsize=12, fontweight='bold')
            ax1.legend(loc='upper right', fontsize=10)
            ax1.set_yticks([])
            
            # Panel 2: Count in each interval
            ax2 = axes[1]
            
            # Divide into 1-second intervals
            interval_edges = np.arange(0, total_time + 1, 1)
            counts_per_interval = []
            
            for i in range(len(interval_edges) - 1):
                start, end = interval_edges[i], interval_edges[i+1]
                count = np.sum((event_times >= start) & (event_times < end))
                counts_per_interval.append(count)
            
            # Only show intervals up to current time
            n_complete = int(current_time)
            
            if n_complete > 0:
                x_vals = np.arange(n_complete)
                y_vals = counts_per_interval[:n_complete]
                
                colors = ['steelblue' if c == lambda_rate else 'orange' 
                         for c in y_vals]
                
                ax2.bar(x_vals, y_vals, color=colors, alpha=0.7, edgecolor='black')
                ax2.axhline(lambda_rate, color='red', linestyle='--', linewidth=2,
                           label=f'Expected λ = {lambda_rate}')
                
                ax2.set_xlabel('Time interval (seconds)', fontsize=11)
                ax2.set_ylabel('Number of events', fontsize=11)
                ax2.set_title('Events per Second (should be Poisson distributed)', 
                             fontsize=12, fontweight='bold')
                ax2.legend(fontsize=10)
                ax2.grid(True, alpha=0.3, axis='y')
            
            # Panel 3: Theoretical Poisson distribution
            ax3 = axes[2]
            
            k_vals = np.arange(0, 15)
            poisson_pmf = poisson.pmf(k_vals, lambda_rate)
            
            ax3.bar(k_vals, poisson_pmf, color='steelblue', alpha=0.7, edgecolor='black')
            ax3.axvline(lambda_rate, color='red', linestyle='--', linewidth=2,
                       label=f'Mean λ = {lambda_rate}')
            
            # Overlay empirical distribution if we have data
            if n_complete > 0:
                unique, counts = np.unique(counts_per_interval[:n_complete], return_counts=True)
                empirical_pmf = counts / n_complete
                ax3.scatter(unique, empirical_pmf, s=200, c='orange', zorder=10,
                           edgecolors='darkorange', linewidths=2, 
                           label=f'Observed (n={n_complete} intervals)')
            
            ax3.set_xlabel('Events per interval (k)', fontsize=11)
            ax3.set_ylabel('Probability P(X = k)', fontsize=11)
            ax3.set_title('Theoretical Poisson(λ=5) Distribution', 
                         fontsize=12, fontweight='bold')
            ax3.legend(fontsize=10)
            ax3.grid(True, alpha=0.3, axis='y')
            
            plt.tight_layout()
        
        n_frames = int(total_time / dt)
        anim = FuncAnimation(fig, update, frames=n_frames, interval=50, repeat=True)
        
        print(f"Saving timeline animation to {filename}...")
        writer = PillowWriter(fps=10)
        anim.save(filename, writer=writer)
        print("Done!")
        
        return anim


def create_simple_static_explanation():
    """
    Create a single comprehensive figure explaining Poisson basics.
    """
    fig = plt.figure(figsize=(16, 10))
    
    # Create grid layout
    gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)
    
    lambda_val = 5
    
    # Panel 1: What is Poisson? (title panel)
    ax_title = fig.add_subplot(gs[0, :])
    ax_title.axis('off')
    
    title_text = """
WHAT IS POISSON DISTRIBUTION?
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Describes the number of events occurring in a fixed interval when:
  1. Events occur independently
  2. Events occur at a CONSTANT AVERAGE RATE (λ)
  3. Two events cannot occur at exactly the same instant

Formula: P(X = k) = (λᵏ × e⁻λ) / k!       where λ = average rate, k = number of events

Examples: Phone calls per hour, radioactive decay, typos per page, goals in soccer, website clicks per minute
    """
    
    ax_title.text(0.05, 0.5, title_text, transform=ax_title.transAxes,
                 fontfamily='monospace', fontsize=11, verticalalignment='center',
                 bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.3))
    
    # Panel 2: Poisson PMF for different λ
    ax2 = fig.add_subplot(gs[1, 0])
    
    lambda_values = [1, 3, 5, 10]
    k_vals = np.arange(0, 20)
    
    for lam in lambda_values:
        pmf = poisson.pmf(k_vals, lam)
        ax2.plot(k_vals, pmf, 'o-', label=f'λ = {lam}', linewidth=2, markersize=6)
    
    ax2.set_xlabel('Number of events (k)', fontsize=11)
    ax2.set_ylabel('Probability P(X = k)', fontsize=11)
    ax2.set_title('Poisson Distribution for Different Rates', fontsize=12, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3)
    
    # Panel 3: Key property - Mean = Variance = λ
    ax3 = fig.add_subplot(gs[1, 1])
    
    lambdas = np.arange(1, 21)
    means = lambdas
    variances = lambdas
    
    ax3.plot(lambdas, means, 'o-', label='Mean', linewidth=2, markersize=6, color='blue')
    ax3.plot(lambdas, variances, 's--', label='Variance', linewidth=2, markersize=6, color='red')
    
    ax3.set_xlabel('Parameter λ', fontsize=11)
    ax3.set_ylabel('Value', fontsize=11)
    ax3.set_title('Key Property: Mean = Variance = λ', fontsize=12, fontweight='bold')
    ax3.legend(fontsize=10)
    ax3.grid(True, alpha=0.3)
    
    # Panel 4: Real example - simulation
    ax4 = fig.add_subplot(gs[1, 2])
    
    np.random.seed(42)
    n_samples = 1000
    samples = poisson.rvs(lambda_val, size=n_samples)
    
    counts, bins, _ = ax4.hist(samples, bins=np.arange(-0.5, 15.5, 1), 
                               color='steelblue', alpha=0.7, edgecolor='black',
                               density=True, label=f'{n_samples} samples')
    
    # Overlay theoretical
    k_theory = np.arange(0, 15)
    pmf_theory = poisson.pmf(k_theory, lambda_val)
    ax4.plot(k_theory, pmf_theory, 'ro-', linewidth=3, markersize=10, 
            label='Theory')
    
    ax4.set_xlabel('Number of events (k)', fontsize=11)
    ax4.set_ylabel('Probability', fontsize=11)
    ax4.set_title(f'Simulation vs Theory (λ={lambda_val})', fontsize=12, fontweight='bold')
    ax4.legend(fontsize=10)
    ax4.grid(True, alpha=0.3)
    
    # Panel 5: Binomial approximation
    ax5 = fig.add_subplot(gs[2, 0])
    
    n_trials = [10, 50, 100, 500]
    k_range = np.arange(0, 15)
    
    for n in n_trials:
        p = lambda_val / n
        if p <= 1:  # Valid probability
            binom_pmf = binom.pmf(k_range, n, p)
            ax5.plot(k_range, binom_pmf, 'o--', label=f'Binomial(n={n}, p={p:.3f})', 
                    alpha=0.6, linewidth=1.5)
    
    poisson_pmf = poisson.pmf(k_range, lambda_val)
    ax5.plot(k_range, poisson_pmf, 'r-', linewidth=3, label=f'Poisson(λ={lambda_val})')
    
    ax5.set_xlabel('k', fontsize=11)
    ax5.set_ylabel('Probability', fontsize=11)
    ax5.set_title('Poisson as Limit of Binomial', fontsize=12, fontweight='bold')
    ax5.legend(fontsize=9)
    ax5.grid(True, alpha=0.3)
    
    # Panel 6: Real-world example visualization
    ax6 = fig.add_subplot(gs[2, 1:])
    
    # Simulate phone calls over 24 hours (1 per hour on average)
    np.random.seed(123)
    hours = 24
    calls_per_hour = poisson.rvs(3, size=hours)
    
    colors = ['green' if c <= 3 else 'orange' if c <= 5 else 'red' 
              for c in calls_per_hour]
    
    bars = ax6.bar(range(hours), calls_per_hour, color=colors, alpha=0.7, edgecolor='black')
    ax6.axhline(3, color='blue', linestyle='--', linewidth=2, label='Average λ=3 calls/hour')
    
    ax6.set_xlabel('Hour of day', fontsize=11)
    ax6.set_ylabel('Number of calls', fontsize=11)
    ax6.set_title('Example: Phone Calls Arriving at Call Center (Poisson λ=3)', 
                 fontsize=12, fontweight='bold')
    ax6.legend(fontsize=10)
    ax6.grid(True, alpha=0.3, axis='y')
    ax6.set_xticks(range(0, 24, 2))
    
    plt.suptitle('Poisson Distribution: The Basics', fontsize=16, fontweight='bold', y=0.98)
    
    plt.savefig('poisson_basics_explained.png', dpi=300, bbox_inches='tight')
    print("Basic explanation saved: poisson_basics_explained.png")
    plt.show()
    
    return fig


if __name__ == '__main__':
    print("=" * 70)
    print("POISSON DISTRIBUTION: FUNDAMENTAL EXPLANATION")
    print("=" * 70)
    print()
    
    # 1. Simple static explanation (quick overview)
    print("1. Creating simple static explanation...")
    create_simple_static_explanation()
    
    # 2. Raindrops visualization (spatial Poisson)
    print("\n2. Creating raindrops visualization...")
    animator = PoissonBasicsAnimation(lambda_rate=5)
    animator.create_raindrops_visualization('poisson_raindrops.png')
    
    # 3. Binomial to Poisson animation (mathematical foundation)
    print("\n3. Creating Binomial→Poisson animation (this takes time)...")
    animator.create_binomial_to_poisson_animation('binomial_to_poisson.gif')
    
    # 4. Timeline animation (temporal Poisson)
    print("\n4. Creating timeline animation (this takes time)...")
    animator.create_events_over_time_animation('poisson_timeline.gif')
    
    print("\n" + "=" * 70)
    print("DONE! Files created:")
    print("  - poisson_basics_explained.png (comprehensive overview)")
    print("  - poisson_raindrops.png (spatial Poisson process)")
    print("  - binomial_to_poisson.gif (why Poisson emerges)")
    print("  - poisson_timeline.gif (events over time)")
    print("=" * 70)
    
    plt.show()
