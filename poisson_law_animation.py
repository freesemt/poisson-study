"""
Animation: Poisson's Law in Chromatography

Explains the compound Poisson process from Pasti et al. 2005, showing how:
1. The NUMBER of adsorption events follows a Poisson distribution
2. Each event causes a random delay (jump)
3. The total retention time is the sum of all delays

Theory reference: Pasti et al. 2005, Anal. Chem. 77, 2524-2535
"Single-Molecule Observation and Chromatography Unified by Lévy Process Representation"
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from scipy.stats import poisson, expon
import matplotlib.patches as mpatches


class PoissonProcessAnimation:
    """
    Visualize Poisson's law in chromatography context.
    
    Shows three synchronized panels:
    1. Poisson distribution of number of events
    2. Individual molecule trajectories showing random jumps
    3. Resulting retention time distribution
    """
    
    def __init__(self, lambda_rate=10, tau_mean=1.0, n_molecules=1000):
        """
        Parameters
        ----------
        lambda_rate : float
            Mean number of adsorption events (Poisson parameter λ)
        tau_mean : float
            Mean adsorption time per event
        n_molecules : int
            Number of molecules to simulate
        """
        self.lambda_rate = lambda_rate
        self.tau_mean = tau_mean
        self.n_molecules = n_molecules
        
        # Setup figure
        self.fig = plt.figure(figsize=(16, 10))
        self.setup_subplots()
        
        # Animation state
        self.current_frame = 0
        self.max_molecules_shown = 50  # Show fewer for clarity
        
    def setup_subplots(self):
        """Create the three-panel layout"""
        # Panel 1: Poisson distribution (top left)
        self.ax1 = plt.subplot(2, 3, 1)
        self.ax1.set_title('Poisson Distribution of Events\n' + 
                          f'P(N = n) with λ = {self.lambda_rate}',
                          fontsize=12, fontweight='bold')
        self.ax1.set_xlabel('Number of adsorption events (n)')
        self.ax1.set_ylabel('Probability P(N = n)')
        self.ax1.grid(True, alpha=0.3)
        
        # Panel 2: Molecule trajectories (top middle + right, spans 2 columns)
        self.ax2 = plt.subplot(2, 3, (2, 3))
        self.ax2.set_title('Individual Molecule Paths\n' +
                          '(Each molecule experiences n random jumps)',
                          fontsize=12, fontweight='bold')
        self.ax2.set_xlabel('Time')
        self.ax2.set_ylabel('Molecule index')
        self.ax2.set_xlim(0, self.lambda_rate * self.tau_mean * 3)
        
        # Panel 3: Retention time histogram (bottom left)
        self.ax3 = plt.subplot(2, 3, 4)
        self.ax3.set_title('Retention Time Distribution\n' +
                          'Sum of all jumps per molecule',
                          fontsize=12, fontweight='bold')
        self.ax3.set_xlabel('Total retention time')
        self.ax3.set_ylabel('Frequency')
        self.ax3.grid(True, alpha=0.3)
        
        # Panel 4: Explanation text (bottom middle + right)
        self.ax4 = plt.subplot(2, 3, (5, 6))
        self.ax4.axis('off')
        
    def generate_molecule_data(self):
        """
        Generate adsorption events for all molecules.
        
        Returns
        -------
        n_events : ndarray
            Number of events for each molecule (Poisson distributed)
        event_times : list of ndarrays
            Cumulative times for each molecule
        """
        # Number of events per molecule follows Poisson(λ)
        n_events = poisson.rvs(self.lambda_rate, size=self.n_molecules)
        
        # Generate event times (exponentially distributed delays)
        event_times = []
        for n in n_events:
            if n > 0:
                # Random delays for each event
                delays = expon.rvs(scale=self.tau_mean, size=n)
                # Cumulative sum gives trajectory
                cumulative = np.cumsum(delays)
                event_times.append(cumulative)
            else:
                # No adsorption events
                event_times.append(np.array([]))
        
        return n_events, event_times
    
    def init_animation(self):
        """Initialize animation"""
        return []
    
    def update(self, frame):
        """Update animation frame"""
        self.current_frame = frame
        n_shown = min(frame + 1, self.max_molecules_shown)
        
        # Clear all axes
        self.ax1.clear()
        self.ax2.clear()
        self.ax3.clear()
        self.ax4.clear()
        
        # Regenerate data for consistency
        n_events, event_times = self.generate_molecule_data()
        
        # Panel 1: Poisson distribution
        max_n = min(30, int(self.lambda_rate * 3))
        n_values = np.arange(0, max_n)
        pmf = poisson.pmf(n_values, self.lambda_rate)
        
        bars = self.ax1.bar(n_values, pmf, color='steelblue', alpha=0.7, edgecolor='black')
        
        # Highlight the values actually seen so far
        if n_shown > 0:
            unique, counts = np.unique(n_events[:n_shown], return_counts=True)
            empirical_pmf = counts / n_shown
            for n_val, emp_prob in zip(unique, empirical_pmf):
                if n_val < len(bars):
                    bars[int(n_val)].set_color('orange')
                    bars[int(n_val)].set_alpha(0.9)
        
        # Expected value line
        self.ax1.axvline(self.lambda_rate, color='red', linestyle='--', 
                        linewidth=2, label=f'Mean λ = {self.lambda_rate}')
        
        self.ax1.set_title(f'Poisson Distribution of Events\nλ = {self.lambda_rate}',
                          fontsize=12, fontweight='bold')
        self.ax1.set_xlabel('Number of adsorption events (n)')
        self.ax1.set_ylabel('Probability P(N = n)')
        self.ax1.legend()
        self.ax1.grid(True, alpha=0.3)
        
        # Panel 2: Molecule trajectories
        for i in range(n_shown):
            times = event_times[i]
            if len(times) > 0:
                # Draw trajectory as steps
                y_pos = i
                x_positions = np.concatenate([[0], times])
                y_positions = np.ones(len(x_positions)) * y_pos
                
                # Draw jumps as vertical lines
                for j, t in enumerate(times):
                    self.ax2.plot([t, t], [y_pos - 0.3, y_pos + 0.3], 
                                 'r-', linewidth=2, alpha=0.6)
                
                # Draw horizontal waiting periods
                self.ax2.plot(x_positions, y_positions, 'o-', 
                            color='steelblue', markersize=4, linewidth=1.5, alpha=0.7)
                
                # Total time arrow
                total_time = times[-1]
                self.ax2.annotate('', xy=(total_time, y_pos), xytext=(0, y_pos),
                                arrowprops=dict(arrowstyle='->', lw=2, color='green', alpha=0.5))
            else:
                # No events - just a point at origin
                self.ax2.plot(0, i, 'bo', markersize=6)
        
        self.ax2.set_title(f'Molecule Trajectories (showing {n_shown}/{self.n_molecules})\n' +
                          'Red bars = adsorption events',
                          fontsize=12, fontweight='bold')
        self.ax2.set_xlabel('Time (arbitrary units)')
        self.ax2.set_ylabel('Molecule index')
        self.ax2.set_ylim(-1, max(n_shown, 10))
        self.ax2.set_xlim(0, self.lambda_rate * self.tau_mean * 3)
        self.ax2.grid(True, alpha=0.3, axis='x')
        
        # Panel 3: Retention time distribution
        if n_shown > 0:
            retention_times = []
            for times in event_times[:n_shown]:
                if len(times) > 0:
                    retention_times.append(times[-1])
                else:
                    retention_times.append(0)
            
            retention_times = np.array(retention_times)
            
            # Histogram
            self.ax3.hist(retention_times, bins=30, color='steelblue', 
                         alpha=0.7, edgecolor='black', density=True)
            
            # Theoretical mean (Gamma distribution mean)
            theoretical_mean = self.lambda_rate * self.tau_mean
            self.ax3.axvline(theoretical_mean, color='red', linestyle='--',
                           linewidth=2, label=f'Theory: λ×τ̄ = {theoretical_mean:.1f}')
            
            # Empirical mean
            empirical_mean = np.mean(retention_times)
            self.ax3.axvline(empirical_mean, color='orange', linestyle='--',
                           linewidth=2, label=f'Observed: {empirical_mean:.1f}')
            
            self.ax3.set_title(f'Retention Time Distribution (n={n_shown})',
                              fontsize=12, fontweight='bold')
            self.ax3.set_xlabel('Total retention time')
            self.ax3.set_ylabel('Probability density')
            self.ax3.legend()
            self.ax3.grid(True, alpha=0.3)
        
        # Panel 4: Explanation
        self.ax4.axis('off')
        
        explanation = """
POISSON'S LAW IN CHROMATOGRAPHY
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Key Concept: COMPOUND POISSON PROCESS

1. NUMBER of adsorption events follows Poisson distribution:
   P(N = n) = (λⁿ × e⁻λ) / n!
   
   where λ = mean number of events

2. Each event causes a RANDOM DELAY τ
   (typically exponentially distributed with mean τ̄)

3. Total retention time = Sum of all delays:
   tᵣ = τ₁ + τ₂ + ... + τₙ
   
   This is a GAMMA distribution when delays are exponential!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Why it matters:
• Different molecules experience different n (random!)
• Each n gives different total time
• Result: Peak broadening in chromatography

Reference: Pasti et al. 2005, Anal. Chem. 77, 2524-2535
"""
        
        self.ax4.text(0.05, 0.95, explanation, transform=self.ax4.transAxes,
                     verticalalignment='top', fontfamily='monospace',
                     fontsize=10, bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))
        
        # Add progress indicator
        progress_text = f"Frame {frame + 1} / {self.max_molecules_shown}"
        self.ax4.text(0.95, 0.05, progress_text, transform=self.ax4.transAxes,
                     ha='right', va='bottom', fontsize=10, style='italic')
        
        plt.tight_layout()
        
        return []
    
    def create_animation(self, filename='poisson_law_animation.gif', fps=5):
        """
        Create and save the animation.
        
        Parameters
        ----------
        filename : str
            Output filename
        fps : int
            Frames per second
        """
        print(f"Creating animation with {self.max_molecules_shown} frames...")
        
        anim = FuncAnimation(
            self.fig, 
            self.update,
            init_func=self.init_animation,
            frames=self.max_molecules_shown,
            interval=1000/fps,
            blit=True,
            repeat=True
        )
        
        print(f"Saving to {filename}...")
        writer = PillowWriter(fps=fps)
        anim.save(filename, writer=writer)
        print(f"Animation saved successfully!")
        
        return anim


def create_static_summary():
    """
    Create a static summary figure explaining Poisson's law.
    """
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    lambda_rate = 10
    tau_mean = 1.0
    n_molecules = 5000
    
    # Generate data
    n_events = poisson.rvs(lambda_rate, size=n_molecules)
    
    retention_times = []
    for n in n_events:
        if n > 0:
            delays = expon.rvs(scale=tau_mean, size=n)
            retention_times.append(np.sum(delays))
        else:
            retention_times.append(0)
    retention_times = np.array(retention_times)
    
    # Panel 1: Poisson PMF
    ax1 = axes[0, 0]
    n_vals = np.arange(0, 25)
    pmf = poisson.pmf(n_vals, lambda_rate)
    ax1.bar(n_vals, pmf, color='steelblue', alpha=0.7, edgecolor='black')
    ax1.axvline(lambda_rate, color='red', linestyle='--', linewidth=2, 
               label=f'Mean λ = {lambda_rate}')
    ax1.set_xlabel('Number of events (n)', fontsize=11)
    ax1.set_ylabel('Probability P(N = n)', fontsize=11)
    ax1.set_title('1. Poisson Distribution\nNumber of adsorption events', 
                 fontsize=12, fontweight='bold')
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # Panel 2: Empirical distribution
    ax2 = axes[0, 1]
    counts, bins, _ = ax2.hist(n_events, bins=np.arange(-0.5, 25.5, 1), 
                               color='orange', alpha=0.7, edgecolor='black', density=True)
    ax2.plot(n_vals, pmf, 'ro-', linewidth=2, markersize=8, label='Theory')
    ax2.set_xlabel('Number of events (n)', fontsize=11)
    ax2.set_ylabel('Observed frequency', fontsize=11)
    ax2.set_title(f'2. Empirical Verification\n(n = {n_molecules} molecules)', 
                 fontsize=12, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3)
    
    # Panel 3: Example trajectories
    ax3 = axes[1, 0]
    n_examples = 15
    np.random.seed(42)
    for i in range(n_examples):
        n = n_events[i]
        if n > 0:
            delays = expon.rvs(scale=tau_mean, size=n)
            times = np.cumsum(delays)
            
            # Draw trajectory
            x_pos = np.concatenate([[0], times])
            y_pos = np.ones(len(x_pos)) * i
            ax3.plot(x_pos, y_pos, 'o-', markersize=5, linewidth=1.5)
            
            # Mark events
            for t in times:
                ax3.plot([t, t], [i-0.3, i+0.3], 'r-', linewidth=2, alpha=0.6)
    
    ax3.set_xlabel('Time', fontsize=11)
    ax3.set_ylabel('Molecule index', fontsize=11)
    ax3.set_title('3. Individual Trajectories\nRed bars = adsorption events', 
                 fontsize=12, fontweight='bold')
    ax3.set_ylim(-1, n_examples)
    ax3.grid(True, alpha=0.3, axis='x')
    
    # Panel 4: Retention time distribution (Gamma)
    ax4 = axes[1, 1]
    ax4.hist(retention_times, bins=50, color='steelblue', alpha=0.7, 
            edgecolor='black', density=True, label='Simulated')
    
    # Theoretical Gamma distribution
    from scipy.stats import gamma
    k = lambda_rate  # shape parameter
    theta = tau_mean  # scale parameter
    t_vals = np.linspace(0, np.max(retention_times), 200)
    gamma_pdf = gamma.pdf(t_vals, a=k, scale=theta)
    ax4.plot(t_vals, gamma_pdf, 'r-', linewidth=3, label='Gamma theory')
    
    ax4.axvline(lambda_rate * tau_mean, color='green', linestyle='--', 
               linewidth=2, label=f'Mean = {lambda_rate * tau_mean}')
    
    ax4.set_xlabel('Total retention time', fontsize=11)
    ax4.set_ylabel('Probability density', fontsize=11)
    ax4.set_title('4. Resulting Distribution\nGamma(k=λ, θ=τ̄)', 
                 fontsize=12, fontweight='bold')
    ax4.legend(fontsize=10)
    ax4.grid(True, alpha=0.3)
    
    plt.suptitle('Poisson\'s Law in Chromatography: Compound Poisson Process',
                fontsize=14, fontweight='bold', y=0.995)
    
    plt.tight_layout()
    plt.savefig('poisson_law_summary.png', dpi=300, bbox_inches='tight')
    print("Static summary saved: poisson_law_summary.png")
    plt.show()


if __name__ == '__main__':
    print("=" * 70)
    print("POISSON'S LAW ANIMATION FOR CHROMATOGRAPHY")
    print("=" * 70)
    print()
    print("This demonstrates the compound Poisson process from:")
    print("Pasti et al. 2005, Anal. Chem. 77, 2524-2535")
    print()
    
    # Create static summary first (quick)
    print("\n1. Creating static summary figure...")
    create_static_summary()
    
    # Then create animation (slower)
    print("\n2. Creating animated explanation...")
    animator = PoissonProcessAnimation(lambda_rate=10, tau_mean=1.0, n_molecules=1000)
    anim = animator.create_animation(
        filename='poisson_law_animation.gif',
        fps=3  # Slower for better understanding
    )
    
    print("\n" + "=" * 70)
    print("DONE! Files created:")
    print("  - poisson_law_summary.png (static explanation)")
    print("  - poisson_law_animation.gif (animated demo)")
    print("=" * 70)
    
    plt.show()
