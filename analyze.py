import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def analyze():
    if not os.path.exists("results.csv"):
        print("results.csv not found. Run benchmark.py first.")
        return

    df = pd.read_csv("results.csv")
    
    # 1. Print Summary Table
    print("# Empirical Analysis Results\n")
    print(df.to_string(index=False))
    
    # 2. Plotting
    try:
        sns.set_theme(style="whitegrid")
        
        # Plot 1: Insertion Time vs Size
        plt.figure(figsize=(12, 6))
        sns.lineplot(data=df, x="Size", y="InsertTime", hue="Structure", style="Pattern", markers=True)
        plt.yscale("log")
        plt.xscale("log")
        plt.title("Insertion Time vs Dataset Size (Log Scale)")
        plt.savefig("insertion_time.png")
        plt.close()

        # Plot 2: Search Time vs Size
        plt.figure(figsize=(12, 6))
        sns.lineplot(data=df, x="Size", y="SearchTime", hue="Structure", style="Pattern", markers=True)
        plt.yscale("log")
        plt.xscale("log")
        plt.title("Search Time vs Dataset Size (Log Scale)")
        plt.savefig("search_time.png")
        plt.close()

        # Plot 3: Tree Height vs Size
        tree_df = df[df["Structure"].isin(["BST", "RBT"])]
        plt.figure(figsize=(10, 6))
        # Filter out height N/A or non-numeric
        tree_df = tree_df[tree_df["Height"] != "N/A"]
        tree_df["Height"] = pd.to_numeric(tree_df["Height"])
        sns.lineplot(data=tree_df, x="Size", y="Height", hue="Structure", style="Pattern", markers=True)
        plt.title("Tree Height vs Size")
        plt.savefig("tree_height.png")
        plt.close()

        print("\nPlots generated: insertion_time.png, search_time.png, tree_height.png")
        
    except Exception as e:
        print(f"\nCould not generate plots: {e}")
        print("Ensure matplotlib, pandas, and seaborn are installed.")

if __name__ == "__main__":
    analyze()
