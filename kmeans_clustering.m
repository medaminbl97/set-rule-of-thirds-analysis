% Script: kmeans_clustering.m

% Step 1: Load Fixation Data
data = readtable('combined_fixation_data.csv'); % Make sure the file is in the same directory

% Extract fixation points and condition
X = data.("FixationPointX");
Y = data.("FixationPointY");
Condition = data.Condition; % Center or Thirds

% Combine fixation points into a matrix for clustering
fixation_points = [X, Y];

% Step 2: Apply K-Means Clustering
numClusters = 9; % Set the number of clusters
[idx, C] = kmeans(fixation_points, numClusters, 'Distance', 'sqeuclidean', 'Replicates', 10);

% Add cluster labels to the original data
data.Cluster = idx;

% Step 3: Visualize Fixation Points by Condition
figure;
gscatter(X, Y, Condition, ['b', 'r'], 'xo', 8);
title('Fixation Points: Center vs. Thirds');
xlabel('Fixation Point X');
ylabel('Fixation Point Y');
legend('Center', 'Thirds');
saveas(gcf, 'fixation_points_condition.png'); % Save the plot

% Step 4: Visualize K-Means Clustering
figure;
gscatter(X, Y, idx, parula(numClusters), 'o', 8);
hold on;
plot(C(:,1), C(:,2), 'kx', 'MarkerSize', 12, 'LineWidth', 2); % Cluster centers
title('K-Means Clustering on Fixation Points');
xlabel('Fixation Point X');
ylabel('Fixation Point Y');
legend('Cluster 1', 'Cluster 2', 'Cluster 3', 'Cluster Centers');
hold off;
saveas(gcf, 'kmeans_fixation_clusters.png'); % Save the plot
