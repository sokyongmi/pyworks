import math
import tkinter as tk
from tkinter import ttk


UNIT_FACTORS = {
    "길이": {
        "mm": 0.001,
        "cm": 0.01,
        "m": 1,
        "km": 1000,
        "in": 0.0254,
        "ft": 0.3048,
        "yd": 0.9144,
        "mi": 1609.344,
    },
    "무게": {
        "mg": 0.000001,
        "g": 0.001,
        "kg": 1,
        "t": 1000,
        "oz": 0.028349523125,
        "lb": 0.45359237,
    },
    "부피": {
        "mL": 0.001,
        "L": 1,
        "cup": 0.2365882365,
        "pt": 0.473176473,
        "gal": 3.785411784,
    },
    "시간": {
        "초": 1,
        "분": 60,
        "시간": 3600,
        "일": 86400,
    },
    "속도": {
        "m/s": 1,
        "km/h": 1 / 3.6,
        "mph": 0.44704,
    },
}

TEMPERATURE_UNITS = {
    "°C": (1, 0),
    "°F": (5 / 9, -32 * 5 / 9),
    "K": (1, -273.15),
}


def convert_value(value, category, from_unit, to_unit):
    if category == "온도":
        from_factor, from_offset = TEMPERATURE_UNITS[from_unit]
        to_factor, to_offset = TEMPERATURE_UNITS[to_unit]
        base_value = value * from_factor + from_offset
        return (base_value - to_offset) / to_factor

    factors = UNIT_FACTORS[category]
    return value * factors[from_unit] / factors[to_unit]


class UnitConverterApp:
    def __init__(self, root):
        self.root = root
        root.title("단위 변환기")
        # 창 크기를 고정하면 화면 배율(125%, 150% 등)에 따라 아래쪽 결과가 잘려 보이므로
        # 내용물 크기에 맞춰 창이 자동으로 정해지도록 하고, 가로 최소 폭만 지정합니다.
        root.minsize(440, 0)

        main = ttk.Frame(root, padding=24)
        main.pack(fill=tk.BOTH, expand=True)

        ttk.Label(main, text="단위 변환기", font=("맑은 고딕", 18, "bold")).pack(pady=(0, 18))

        ttk.Label(main, text="변환 종류").pack(anchor=tk.W)
        self.category = tk.StringVar(value="길이")
        self.category_box = ttk.Combobox(
            main,
            textvariable=self.category,
            values=("길이", "무게", "온도", "부피", "시간", "속도"),
            state="readonly",
        )
        self.category_box.pack(fill=tk.X, pady=(4, 14))
        self.category_box.bind("<<ComboboxSelected>>", self.update_units)

        ttk.Label(main, text="값").pack(anchor=tk.W)
        self.value_entry = ttk.Entry(main, font=("맑은 고딕", 12))
        self.value_entry.insert(0, "1")
        self.value_entry.pack(fill=tk.X, pady=(4, 12))
        self.value_entry.bind("<Return>", self.convert)

        unit_frame = ttk.Frame(main)
        unit_frame.pack(fill=tk.X)

        self.from_unit = tk.StringVar()
        self.to_unit = tk.StringVar()
        self.from_box = ttk.Combobox(unit_frame, textvariable=self.from_unit, state="readonly")
        self.from_box.pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Label(unit_frame, text="  →  ").pack(side=tk.LEFT)
        self.to_box = ttk.Combobox(unit_frame, textvariable=self.to_unit, state="readonly")
        self.to_box.pack(side=tk.LEFT, fill=tk.X, expand=True)

        ttk.Button(main, text="변환", command=self.convert).pack(fill=tk.X, pady=14)
        self.result = tk.StringVar(value="값과 단위를 선택한 뒤 변환하세요.")
        ttk.Label(main, textvariable=self.result, wraplength=390, anchor=tk.CENTER).pack(pady=4)

        self.update_units()
        self.value_entry.focus_set()

    def update_units(self, event=None):
        category = self.category.get()
        units = tuple(TEMPERATURE_UNITS) if category == "온도" else tuple(UNIT_FACTORS[category])
        self.from_box["values"] = units
        self.to_box["values"] = units
        self.from_unit.set(units[0])
        self.to_unit.set(units[1] if len(units) > 1 else units[0])
        self.result.set("값과 단위를 선택한 뒤 변환하세요.")

    def convert(self, event=None):
        try:
            # "1,000"처럼 천 단위 쉼표가 있어도 숫자로 읽히도록 쉼표와 앞뒤 공백을 제거
            value = float(self.value_entry.get().replace(",", "").strip())
        except ValueError:
            self.result.set("숫자를 입력해 주세요.")
            return

        if not math.isfinite(value):
            self.result.set("유한한 숫자를 입력해 주세요.")
            return

        category = self.category.get()
        from_unit = self.from_unit.get()
        to_unit = self.to_unit.get()

        # 온도는 절대영도(0 K = -273.15 °C)보다 낮을 수 없으므로 입력값을 검사
        if category == "온도" and convert_value(value, category, from_unit, "K") < 0:
            self.result.set("절대영도(0 K, -273.15 °C, -459.67 °F)보다 낮은 온도는 입력할 수 없습니다.")
            return

        result = convert_value(value, category, from_unit, to_unit)
        if not math.isfinite(result):
            self.result.set("변환 결과가 너무 큽니다.")
            return

        # -0 이 표시되지 않도록 0으로 정리
        if result == 0:
            result = 0.0

        self.result.set(f"{value:,.10g} {from_unit} = {result:,.10g} {to_unit}")


if __name__ == "__main__":
    root = tk.Tk()
    UnitConverterApp(root)
    root.mainloop()