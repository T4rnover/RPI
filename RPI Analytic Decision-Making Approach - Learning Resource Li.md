# RPI Analytic Decision-Making Approach

## Introduction

Leaders make decisions. Data can help inform those decisions, analyze problems, and test concepts and ideas. Data analysis is important, but it is only one part of the larger decision-making process.

This resource describes the RPI Analytic Decision-Making Approach: a structured process for turning a question into a statistically and ethically grounded conclusion.

## Avoiding Bias in Analysis

Good analysts avoid seeing only what they already expect to see. Bias can come from anecdotes, preconceived ideas, or trying to force data into a familiar pattern.

The goal is to evaluate evidence objectively, let results speak for themselves, and remain careful and ethical throughout the process.

## Step 1: Frame a Hypothesis Relevant to the Question

Start with a clearly defined question or decision. Examples include:

- Will we make money selling this product?
- Will this drug formulation cure this disease?
- Does smoking cause lung cancer?
- Can we make our production process more efficient by making this change?
- Does rain cause the growth of grass?

The analyst’s job is to translate the question into a testable hypothesis by identifying the dependent variable and the independent variables that may influence it.

Example:

```text
growth of grass = f(rain)
```

Because grass growth depends on more than rainfall, a fuller specification might be:

```text
growth of grass = f(rain, soil temperature, soil pH, sunlight)
```

This step also involves thinking about the direction of each relationship and making sure the right-hand-side variables are not simply proxies for one another.

## Step 2: Prepare and Clean the Data

Once the hypothesis is defined, gather the necessary data. This is often the most time-consuming part of analytics because data may come from multiple sources and formats.

Common tasks include:

- converting data into a consistent format
- combining multiple sources into one file
- waiting for original research or collection to finish
- generating new variables or features
- deciding whether the dataset is large enough for the study

An example is combining height and weight into Body Mass Index (BMI) to create a more useful variable for analysis.

## Step 3: Use Visualization and Descriptive Techniques

Before using advanced statistical methods, inspect the data visually. Visualization can reveal:

- trends over time
- cycles and seasonal patterns
- whether the data is stationary or nonstationary
- outliers that may need further review
- relationships between variables

Simple charts, PivotTables, and PivotCharts can answer many questions or point to relationships worth testing more formally.

## Step 4: Deploy Analytical Techniques and Methods

Use statistical methods and software to test the hypothesis. This is an iterative process:

1. Choose a method based on the question and data.
2. Run the model.
3. Validate the results.
4. Refine the specification if needed.
5. Repeat until the model is a strong representation of the relationships being studied.

Validation helps confirm that the equation is sound, the variables matter, and the error term does not contain systematic patterns.

More data usually leads to a better, tighter model. The goal is to extract as much reliable insight as possible before drawing conclusions.

## Step 5: Interpret the Results and Draw Actionable Conclusions

At this stage, you can assess the strength of the relationships identified and turn them into action-oriented recommendations. Good documentation matters because it supports review, reproduction, and accountability.

Analytic results are not the final answer. They are one input into a broader decision that may also be shaped by organizational priorities, capacity, strategy, or politics.

Modern tools like machine learning may relax some constraints, but the underlying principles of careful analysis and documentation still apply.

## Conclusion

The main lesson of the RPI Analytic Decision-Making Approach is that analytics is a disciplined way to move from an ambiguous question to a grounded answer.

The hardest part is often not the statistics. It is making sure the full system surrounding the question has been represented accurately enough to support reliable conclusions.

No analytical question exists in a vacuum. Understanding context is essential to producing accurate results.

## Further Learning

- Coursera: *Solving Business Problems Using Data Analytics*

This resource provides a broader look at the analytics process.


