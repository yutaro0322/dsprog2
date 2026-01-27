from ortools.sat.python import cp_model

def solve_shift():
    model = cp_model.CpModel()

    # --- データの設定 ---
    num_employees = 3
    num_days = 3
    employees = range(num_employees)
    days = range(num_days)

    # --- 変数の定義 ---
    # shift[(e, d)] が 1 なら、従業員 e が 日 d に出勤
    shifts = {}
    for e in employees:
        for d in days:
            shifts[(e, d)] = model.NewBoolVar(f'shift_e{e}_d{d}')

    # --- 制約条件 ---

    # 1. 各日に必ず1人割り当てる
    for d in days:
        model.Add(sum(shifts[(e, d)] for e in employees) == 1)

    # 2. 各従業員は最大で2日まで（働きすぎ防止）
    for e in employees:
        model.Add(sum(shifts[(e, d)] for d in days) <= 2)

    # --- 実行 ---
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    # --- 結果の整理 ---
    results = []
    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        for d in days:
            for e in employees:
                if solver.Value(shifts[(e, d)]) == 1:
                    results.append({"day": d, "employee": f"スタッフ{e}"})
    return results


if __name__ == "__main__":
    results = solve_shift()
    for result in results:
        print(f"Day {result['day']}: {result['employee']}")