classdef MLLogisticRegression
    methods (Static)
        % Sigmoid function
        function g = sigmoid(z)
            g = 1 ./ (1 + exp(-z));
        end

        % Compute Gradient and Cost function for Logistic Regression with optional Regularization
        function [C, grad] = costFunction(beta, X, y, lambda)
            if nargin < 4
                lambda = 0; % Default to no regularization
            end
            m = length(y);
            h = MLLogisticRegression.sigmoid(X * beta);
            
            % Regularization term for cost
            regTerm = (lambda / (2 * m)) * sum(beta(2:end).^2); % Skip beta(1) for regularization
            C = -(1/m) * (log(h)' * y +  log(1 - h)' * (1 - y)) + regTerm;

            % Regularization term for gradient
            grad = (1/m) * X' * (h - y);
            grad(2:end) = grad(2:end) + (lambda / m) * beta(2:end); % Regularize only beta(2:end)
        end

        % Gradient descent method with cost tracking and optional Regularization
        function [beta, C] = gradientDescent(X, y, beta, alpha, iter, lambda)
            if nargin < 6
                lambda = 0; % Default to no regularization
            end
            C = zeros(iter, 1);
            for i = 1:iter
                [C0, grad] = MLLogisticRegression.costFunction(beta, X, y, lambda);
                C(i) = C0;
                beta = beta - alpha * grad;
            end
        end

        % Prediction function for Logistic Regression
        function y_pred = predict(X, beta, returnValue)
            if nargin < 3
                y_pred = X * beta >= 0;
            elseif returnValue == "value"
                y_pred = MLLogisticRegression.sigmoid(X * beta);
            end
        end

        % Recognition Rate (Accuracy)
        function ER = recognitionRate(X, y, beta)
            ER = mean((MLLogisticRegression.predict(X, beta)) == y);
        end

        % Confusion Matrix
        function Km = confusionsMatrix(X, y, beta)
            z = X * beta;
            Km(1,1) = sum(y == 0 & z < 0);      % True Negative (TN)
            Km(2,1) = sum(y == 0 & z >= 0);     % False Positive (FP)
            Km(1,2) = sum(y == 1 & z < 0);      % False Negative (FN)
            Km(2,2) = sum(y == 1 & z >= 0);     % True Positive (TP)
        end
        function plotDecisionBoundary(beta, X, y)
            % Plot Decision Boundary for Logistic Regression (Linear)
            % beta: Parameter vector
            % X: Data matrix with observations of input variables
            % y: Output variable observations
        
            % Define the range for the x-axis
            plot_x = [min(X(:, 2)) - 2, max(X(:, 2)) + 2];
        
            % Calculate the corresponding y-axis values for the decision boundary
            plot_y = (-1 / beta(3)) * (beta(2) * plot_x + beta(1));
        
            % Plot the decision boundary
            plot(plot_x, plot_y, 'k-', 'LineWidth', 2);
        end
    end
end
