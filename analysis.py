import ast
import os
import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import statsmodels.formula.api as smf
from scipy.stats import chi2_contingency
from statsmodels.stats.anova import anova_lm

#Using these so we know wher to write the output.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "analysis_results")

#Current weeks to analyze.
WEEKS = ["Week1", "Week2", "Week3", "Week4", "Week5", "Week6", "Week7"]
MODELS = ["ChatGPT", "Claude", "Gemini"]
#Colors used by the bar graph.
COLORS = {"ChatGPT": "#2a78d6", "Claude": "#eb6834", "Gemini": "#1baf7a"}
#Difficulty of each task found during the pilot. 
DIFFICULTY = {
    "HumanEval/75": "Easy", "HumanEval/127": "Easy", "HumanEval/137": "Easy",
    "HumanEval/1": "Medium", "HumanEval/115": "Medium", "HumanEval/129": "Medium",
    "HumanEval/132": "Hard", "HumanEval/145": "Hard", "HumanEval/151": "Hard", "HumanEval/163": "Hard",
}
DIFFICULTIES = ["Easy", "Medium", "Hard"]

#Loads the results from the results folders.
def load_results():
    frames = []
    for week in WEEKS:
        path = os.path.join(BASE_DIR, f"{week}_Results", "eval_summary.csv")
        df = pd.read_csv(path)
        df["Week"] = week
        frames.append(df)
    results = pd.concat(frames, ignore_index=True)

    #convert to True/False.
    results["PassedBase"] = results["Base"] == "pass"
    results["PassedPlus"] = results["Plus"] == "pass"

    results["Difficulty"] = results["Task"].map(DIFFICULTY)
    unknown = results.loc[results["Difficulty"].isna(), "Task"].unique()
    if len(unknown) > 0:
        raise ValueError(f"No difficulty assigned for tasks: {list(unknown)}")
    return results

#Plots a bar graph of the model pass rates for each week.
def plot_pass_rates(df, column, ylabel, title, filename):
    summary = (df.groupby(["Week", "Model"])[column].mean() * 100).reset_index(name="rate")

    sns.set_theme(style="whitegrid")
    #Using this size because it fits better on the research paper. 
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(data=summary, x="Week", y="rate", hue="Model", order=WEEKS, hue_order=["ChatGPT", "Claude", "Gemini"], palette=COLORS, ax=ax)

    ax.set_ylim(0, 100)
    ax.set_xlabel("")
    ax.set_ylabel(ylabel)
    ax.set_title(title)
    sns.despine()
    #The bar graph was not generating correctly without these parameters. 
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.06), ncol=3)

    fig.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, filename)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)

#Returns the line numbers covered by docstrings in the given source code.
def docstring_lines(source, path):
    #Passing the filename means a parse error names the file that caused it.
    tree = ast.parse(source, filename=path)

    lines = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                lines.update(range(first.lineno, first.end_lineno + 1))
    return lines

#Counts the lines of code in each generated solution file for each model.
#Blank lines, comments, and doc strings are not counted as code. 
def count_lines_of_code(df):
    line_counts = []
    for week, model, filename in zip(df["Week"], df["Model"], df["File"]):
        path = os.path.join(BASE_DIR, f"{week}_Results", model, filename)
        with open(path) as python_file:
            source = python_file.read()
        skip = docstring_lines(source, path)

        count = 0
        for line_number, line in enumerate(source.splitlines(), start=1):
            stripped = line.strip()
            #Avoid counting comments and docstrings.
            if stripped and not stripped.startswith("#") and line_number not in skip:
                count += 1
        line_counts.append(count)
    df["LinesOfCode"] = line_counts
    return df

#Plots a bar graph of the average lines of code for each model and week.
def plot_average_loc(df):
    #Groupby then take the mean. 
    summary = df.groupby(["Week", "Model"])["LinesOfCode"].mean().reset_index(name="lines")

    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(data=summary, x="Week", y="lines", hue="Model", order=WEEKS, hue_order=["ChatGPT", "Claude", "Gemini"], palette=COLORS, ax=ax)

    ax.set_xlabel("")
    ax.set_ylabel("Average lines of code")
    ax.set_title("Average lines of code by model/week")
    sns.despine()
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.06), ncol=3)

    fig.tight_layout()
    out_path = os.path.join(OUTPUT_DIR, "average_lines_by_week.png")
    fig.savefig(out_path, dpi=150)
    plt.close(fig)

#Prints each model's mean and standard deviation across weeks.
def print_weekly_stats(df, column):
    weekly = df.groupby(["Model", "Week"])[column].mean().unstack("Week")[WEEKS]

    for model, values in weekly.iterrows():
        week_values = ", ".join(f"{value:.1f}" for value in values)
        #print mean and standard deviation
        print(f"{model} weeks: {week_values}  mean: {values.mean():.3f}  std: {values.std():.3f}")

#chi-square test of homogeneity on pass/fail counts across weeks.
def run_chi_square_tests(df):
    rows = []
    for test_set, column in [("Base", "PassedBase"), ("Plus", "PassedPlus")]:
        for model in MODELS:
            for difficulty in DIFFICULTIES + ["All"]:
                subset = df[df["Model"] == model]
                if difficulty != "All":
                    subset = subset[subset["Difficulty"] == difficulty]
                passed = subset.groupby("Week")[column].sum().reindex(WEEKS, fill_value=0)
                total = subset.groupby("Week")[column].count().reindex(WEEKS, fill_value=0)
                table = pd.DataFrame({"Pass": passed, "Fail": total - passed})

                row = {
                    "TestSet": test_set, "Model": model, "Difficulty": difficulty,
                    "N": int(total.sum()),
                    "WeeklyPassRates": ", ".join(f"{100 * p / t:.0f}" for p, t in zip(passed, total)),
                }
                if table["Pass"].sum() == 0 or table["Fail"].sum() == 0:
                    row.update({"Chi2": float("nan"), "DoF": len(WEEKS) - 1, "PValue": float("nan"),
                                "MinExpected": float("nan"), "PctExpectedBelow5": float("nan"),
                                "Significant": False, "Note": "No variation (all pass or all fail)"})
                else:
                    chi2, p_value, dof, expected = chi2_contingency(table.values)
                    pct_low = 100 * (expected < 5).mean()
                    row.update({"Chi2": chi2, "DoF": dof, "PValue": p_value,
                                "MinExpected": expected.min(), "PctExpectedBelow5": pct_low,
                                "Significant": p_value < 0.05,
                                #Chi-square assumes most expected counts are >= 5.
                                "Note": "Low expected counts; interpret with caution" if pct_low > 20 else ""})
                rows.append(row)
    return pd.DataFrame(rows)

#Two-way ANOVA per model with the week and task difficulty as the factors and lines of codeas the observation.
def run_anova_tests(df):
    rows = []
    for model in MODELS:
        subset = df[df["Model"] == model]
        fit = smf.ols("LinesOfCode ~ C(Week) * C(Difficulty)", data=subset).fit()
        table = anova_lm(fit, typ=2)
        for source, values in table.iterrows():
            rows.append({
                "Model": model,
                "Source": source.replace("C(", "").replace(")", ""),
                "SumSq": values["sum_sq"],
                "DoF": values["df"],
                "F": values["F"],
                "PValue": values["PR(>F)"],
                "Significant": bool(values["PR(>F)"] < 0.05) if pd.notna(values["PR(>F)"]) else "",
            })
    return pd.DataFrame(rows)

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df = load_results()
    #Generating graphs in the analysis_results/ directory 
    plot_pass_rates(df, "PassedBase", "Base tests passed(%)", "HumanEval Base pass rate by model/week", "base_pass_rate_by_week.png")
    plot_pass_rates(df, "PassedPlus", "Plus tests passed(%)", "HumanEval Plus pass rate by model/week", "plus_pass_rate_by_week.png")
    df = count_lines_of_code(df)
    plot_average_loc(df)

    #Print some stats for anlysis
    print("Base pass rate (%)")
    print_weekly_stats(df, "PassedBase")
    print("Plus pass rate (%)")
    print_weekly_stats(df, "PassedPlus")
    print("Average lines of code")
    print_weekly_stats(df, "LinesOfCode")

    #Statistical tests 
    chi_square_results = run_chi_square_tests(df)
    chi_square_results.to_csv(os.path.join(OUTPUT_DIR, "rq1_chi_square_results.csv"), index=False)

    anova_results = run_anova_tests(df)
    anova_results.to_csv(os.path.join(OUTPUT_DIR, "rq2_anova_results.csv"), index=False)

if __name__ == "__main__":
    main()
