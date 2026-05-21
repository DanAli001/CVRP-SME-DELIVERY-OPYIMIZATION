plot_routes(sa_routes, customers, f"Best SA Route - {n} customers")


    avg_nn = np.mean(nn_costs)
    std_nn = np.std(nn_costs)
    avg_nn2opt = np.mean(nn2opt_costs)
    std_nn2opt = np.std(nn2opt_costs)
    avg_sa = np.mean(sa_costs)
    std_sa = np.std(sa_costs)
    avg_sa_time = np.mean(sa_times)

    # Print summary for this size
    print(f"=== Results for {n} customers ===")
    print(f"NN: {avg_nn:.2f} ± {std_nn:.2f}")
    print(f"NN+2-opt: {avg_nn2opt:.2f} ± {std_nn2opt:.2f}")
    print(f"SA: {avg_sa:.2f} ± {std_sa:.2f} | Avg Time: {avg_sa_time:.2f}s\n")


    all_results.append({
        'Customers': n,
        'NN_Avg': avg_nn,
        'NN_Std': std_nn,
        'NN2opt_Avg': avg_nn2opt,
        'NN2opt_Std': std_nn2opt,
        'SA_Avg': avg_sa,
        'SA_Std': std_sa,
        'SA_Time_Avg': avg_sa_time
    })


df = pd.DataFrame(all_results)
print("\n=== Final Comparison Table ===")
print(df.round(2))


print("These are your EXACT column names right now:")
print(df.columns.tolist())


import matplotlib.pyplot as plt

plt.figure(figsize=(13,5))

# Left: Solution Quality
plt.subplot(1,2,1)
plt.plot(df['Customers'], df['NN_Avg'],     'o-', color='red',    label='Nearest Neighbor',      linewidth=3, markersize=10)
plt.plot(df['Customers'], df['NN2opt_Avg'], 's-', color='orange', label='NN + 2-opt',           linewidth=3, markersize=10)
plt.plot(df['Customers'], df['SA_Avg'],     '^-', color='green',  label='Simulated Annealing',   linewidth=4, markersize=12)
plt.xlabel('Number of Customers')
plt.ylabel('Total Distance (km)')
plt.title('Solution Quality Comparison')
plt.legend(fontsize=12)
plt.grid(True, alpha=0.3)

# Right: Runtime
plt.subplot(1,2,2)
plt.plot(df['Customers'], df['SA_Time_Avg'], '^-', color='purple', linewidth=4, markersize=12)
plt.xlabel('Number of Customers')
plt.ylabel('Runtime (seconds)')
plt.title('Simulated Annealing Speed')
plt.grid(True, alpha=0.3)


plt.suptitle('Design and Comparison of Heuristic and Metaheuristic Algorithms\n'
             'for the Vehicle Routing Problem on an Urban Map\n'
             'Aliyu Abdullahi — KASU/20/MTH/1026',
             fontsize=15, fontweight='bold', y=1.05)

plt.tight_layout()
plt.show()

# Percentage improvement
print("\nSimulated Annealing beats Nearest Neighbor by:")
for i in df.index:
    better = (df.loc[i, 'NN_Avg'] - df.loc[i, 'SA_Avg']) / df.loc[i, 'NN_Avg'] * 100
    print(f"   {int(df.loc[i, 'Customers'])} customers → {better:.2f}% shorter routes")


import matplotlib.pyplot as plt

improvements = [3.55, 2.30, 1.42, 1.59, 1.67]
sizes = [20, 40, 60, 80, 100]

plt.figure(figsize=(9,6))
bars = plt.bar(sizes, improvements, color='green', alpha=0.8, edgecolor='black')
plt.xlabel('Number of Customers')
plt.ylabel('Improvement over Nearest Neighbor (%)')
plt.title('Benefit of Simulated Annealing (%)')
plt.grid(True, axis='y', alpha=0.3)


for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 0.05,
             f'{height}%', ha='center', va='bottom', fontweight='bold')

plt.show()


plt.figure(figsize=(8,5))
plt.plot(df['Customers'], df['SA_Time_Avg'], 'o-', color='purple', linewidth=3, markersize=10)
plt.fill_between(df['Customers'], df['SA_Time_Avg']-0.05, df['SA_Time_Avg']+0.05, color='purple', alpha=0.2)
plt.xlabel('Number of Customers')
plt.ylabel('Runtime (seconds)')
plt.title('Scalability of Simulated Annealing')
plt.grid(True, alpha=0.3)
plt.show()
