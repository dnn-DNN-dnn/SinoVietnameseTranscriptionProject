import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('qtagg')
import pickle

save_dir = "G:\OneDrive\OneDrive - Hanoi University of Science and Technology\Research\[24.07.28] Sino-Vietnamese Transcription\Figs"

# Load the figure from the pickle file
with open(f'{save_dir}/FigureObject_epoch_{40}.pickle', 'rb') as f:
	figx = pickle.load(f)

# Show the figure
figx.show()
plt.show()