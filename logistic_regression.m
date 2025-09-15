clc; clear; close all;
% Script: logistic_regression_decision_boundary.m

% Step 1: Load Fixation Data
data = readtable('combined_fixation_data.csv'); % Ensure the file is in the same directory

% Extract features (Fixation Points) and target (Condition)
X = [ones(size(data, 1), 1), data{:, ["FixationPointX", "FixationPointY"]}]; % Add bias term
y = strcmp(data.Condition, 'center'); % Convert 'center' to 1 and 'thirds' to 0

% Step 2: Initialize Parameters
beta = zeros(size(X, 2), 1); % Initialize beta to zeros
alpha = 0.1; % Learning rate
iter = 1000; % Number of iterations

% Step 3: Train Logistic Regression Model
[beta, costHistory] = MLLogisticRegression.gradientDescent(X, y, beta, alpha, iter);

% Step 4: Plot Decision Boundary
figure;
gscatter(X(:, 2), X(:, 3), y, 'rb', 'xo');
hold on;
zeichneEntscheidungsschwelle(beta, X, y,3);
title('Logistic Regression Decision Boundary');
xlabel('Fixation Point X');
ylabel('Fixation Point Y');
legend('Thirds', 'Center', 'Decision Boundary');
hold off;

% Save the plot
saveas(gcf, 'logistic_regression_decision_boundary.png');
