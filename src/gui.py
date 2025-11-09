import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib import colors
from matplotlib.widgets import Button
from simulation import FirePropagationSimulation
import argparse


class SimulationGUI:
    def __init__(self, N=60, outside_temp=25, p_arbre=0.6, interval_ms=500):
        self.N = N
        self.outside_temp = outside_temp
        self.p_arbre = p_arbre
        self.interval_ms = interval_ms

        self.sim = FirePropagationSimulation(self.N, self.outside_temp, self.p_arbre)
        self.running = False

        # 0 empty (brown), 1 tree (green), 2 fire (red), 3 burned (gray)
        cmap = colors.ListedColormap(['saddlebrown', 'green', 'red', 'lightgray'])
        bounds = [0, 1, 2, 3, 4]
        norm = colors.BoundaryNorm(bounds, cmap.N)

        self.fig, self.ax = plt.subplots()
        plt.subplots_adjust(bottom=0.2)
        self.im = self.ax.imshow(self.sim.grid, cmap=cmap, norm=norm)
        self.ax.set_title('Fire Propagation Simulation')
        self.ax.set_xticks([])
        self.ax.set_yticks([])

        # Buttons
        ax_step = plt.axes([0.1, 0.05, 0.15, 0.075])
        ax_start = plt.axes([0.3, 0.05, 0.15, 0.075])
        ax_reset = plt.axes([0.5, 0.05, 0.15, 0.075])

        self.btn_step = Button(ax_step, 'Step')
        self.btn_start = Button(ax_start, 'Start')
        self.btn_reset = Button(ax_reset, 'Reset')

        self.btn_step.on_clicked(self.on_step)
        self.btn_start.on_clicked(self.on_start_stop)
        self.btn_reset.on_clicked(self.on_reset)

        self.ani = animation.FuncAnimation(self.fig, self._animate, interval=self.interval_ms, blit=False)

    def _animate(self, frame):
        if self.running:
            self.sim.step()
            self.im.set_data(self.sim.grid)
        return (self.im,)

    def on_step(self, event):
        self.sim.step()
        self.im.set_data(self.sim.grid)
        self.fig.canvas.draw_idle()

    def on_start_stop(self, event):
        self.running = not self.running
        self.btn_start.label.set_text('Stop' if self.running else 'Start')

    def on_reset(self, event):
        self.sim = FirePropagationSimulation(self.N, self.outside_temp, self.p_arbre)
        self.im.set_data(self.sim.grid)
        self.fig.canvas.draw_idle()


def main():
    gui = SimulationGUI(N=100, outside_temp=15, p_arbre=0.6, interval_ms=1000)
    plt.show()
