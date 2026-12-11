# /// script
# requires-python = ">=3.10,<3.15"
#
# [tool.marimo-studio]
# default = "presentation"
# ///

import marimo

__generated_with = "0.26.0"
app = marimo.App(width="full", layout_file="layouts/problem2.slides.json")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Assignment 1

    Erik Hallberg
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Problem 1 - Frequency control
    ### Input / data
    * The power system in Rike can divided into: North, Central and South.
    * Maximal transmission between North and Central: 6000 MW
    * Maximal transmission between Central and South: 3000 MW
    * Normal reserve operating in 49.9 Hz to 50.1 Hz range
    * Disturbance reserve operating in 49.5 Hz to 49.9 Hz range
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 1.a
    >  Study the scenarios in table 2 and compute the forecasted transmission between the areas in
    the system.

    Let $B_i$ be the balance for the area $i$, we calculate the forecasted balance/imbalance as:
    $$
    B_i = G_{i,\mathrm{planned}} + W_{i,\mathrm{forecast}} - L_{i,\mathrm{forecast}},
    $$
    where G is the planned base generation, $W_i$ is the forecasted wind generation and $L_i$ is the forecasted load.

    $$
    B_N = 9245 + 305 - 4225 = 5325\text{ MW}
    $$

    $$
    B_C = 5575 + 715 - 9715 = -3425\text{ MW}
    $$

    $$
    B_S = 2860 + 890 - 5650 = -1900\text{ MW}
    $$
    """)


@app.cell
def _(mo):
    mo.md(r"""
    This gives the following forecasted transmissions:

    $$
    F_{C \to S} = -B_S = 1900 \text{ MW}
    $$

    $$
    F_{N \to C} = F_{C \to S} - B_C = 1900 + 3425 = 5325 \text{ MW}
    $$
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 1.b, 1.c and 1.d
    For 1.b - 1.d we are asked to find the largest outage that the system can handle. This was solved by setting up the system in excel and then using goal seek to find the maximum allowed outage.

    An overview of the calculation is described below.

    Add add the outage $O_i$ to the balance
    $$
    B_i = G_{i,\mathrm{planned}} + W_{i,\mathrm{actual}} - L_{i,\mathrm{actual}} - O_i
    $$
    Compute the total deficit:
    $$
    P = -(B_N + B_C + B_S)
    $$
    """)


@app.cell
def _(mo):
    mo.md(r"""
    Normal reserve response:
    $$
    \Delta f_{\mathrm{normal}} = -\frac{400}{4000} = -0.1
    $$
    Disturbance reserve response:
    $$
    \Delta f_{\mathrm{dist}} = -\frac{P-400}{3500}
    $$
    Compute balance after reserves response
    $$
     B_i^{\mathrm{after}} = B_i - R_{i,\mathrm{normal}} \Delta f_{\mathrm{normal}} - R_{i,\mathrm{dist}} \Delta f_{\mathrm{dist}}
    $$
    Compute transmissions:
    $$
    F_{C \to S} = -B_S^{\mathrm{after}}
    $$
    $$
    F_{N \to C} = F_{C \to S} - B_C^{\mathrm{after}}
    $$

    Finally, we find the maximum $O_i$ where the frequency stays above 49.5 Hz and none of the transmission lines get overloaded.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The values for 2.b - 2.c can be found in the table below:

    | Part | Outage | Frequency | North → Central (limit 6000 MW) | Central → South (limit 3000 MW) |
    |---|---:|---:|---:|---:|
    | b | 1400 MW in North | **49.500 Hz** | 4525 MW | 1550 MW |
    | c | 1412.5 MW in Central  | 49.525 Hz | **6000 MW** | 1575 MW |
    | d | 1230 MW in South | 49.720 Hz | 5805 MW | **3000 MW** |
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Problem 2 - Electricity price and emissions
    ### Input / data
    * Land wants to decrease CO2 emissions by 20 % in 5 years
    * Electricty demand will increase from 150 TWh/year to 160 TWh/year
    """)


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import sympy as sp

    return mo, pd, sp


@app.cell
def data(pd):
    data = pd.DataFrame({
        "Power source": [
            "Wind power",
            "Hydro power",
            "Nuclear power",
            "Coal condensing",
            "Natural gas"
        ],
        "Production capability": [10, 60, 60, 20, 20], # TWh/year
        "Variable cost min": [30, 40, 100, 300, 450], # [¤/MWh]
        "Variable cost max": [30, 40, 100, 400, 550], # [¤/MWh]
        "CO2 emissions": [0, 0, 0, 1000, 500] # ton/MWh
    }).set_index("Power source")

    data['Variable cost delta'] = data['Variable cost max'] - data['Variable cost min']

    init_demand = 150 # TWh/year
    return (data,)


@app.cell(hide_code=True)
def _2a(co2_emission_2a, mo):
    mo.md(rf"""
    ### 2.a
    > Consider the existing system (i.e., no new wind power and the demand is 150 TWh). What is the electricity price and how large are the CO2 emissions?

    By looking at the data in Table (3) we see that wind, hydro, nuclear power and coal condensing running at max capacity is enough to supply the demand.
    The price will therfore be the price of the last coal condensing unit $\Rightarrow \lambda = 400$  ¤/MWh. Total emission are $20 \times 1 = {co2_emission_2a}$ Mton/year.
    """)


@app.cell
def _(data):
    price_2a = 400
    co2_emission_2a  = data.loc['Coal condensing', 'CO2 emissions'] /1000  * data.loc['Coal condensing', 'Production capability']  # Mton / year
    return (co2_emission_2a,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 2.b
    > Consider the system in five years (i.e., possibility to build new wind power and the demand is 160 TWh) and assume that a CO2 tax is introduced in Land. How high must the tax be in order to reduce the CO2 emissions by 20% compared to the existing system?

    We start by studying the investment cost function for new wind => new wind is function of the electricy price.
    The investment cost function can be written as
    $$
        \text{investment cost}(x) = \begin{cases}
            400 + 5x & 0 \leq x \leq 10 \\
            300 + 15x & 10 < x \leq 20
        \end{cases}.
    $$
    """)


@app.cell
def _(mo):
    mo.md(r"""
    We can get the generation as a function of the electricity price by adding 30 ¤/MWh to the investment cost and then inverting the function:
    $$
        G_{\text{new wind}}(\lambda) = \begin{cases}
            \frac{1}{5} (\lambda - 430) & 430 \leq x \leq 480 \\
             \frac{1}{15} (\lambda - 330 ) & 480 < x \leq 630
        \end{cases}.
    $$

    We now solve for the price and CO2 tax in the two price ranges: (430, 480) and (480, 630). Existing wind, Hydro and Nuclear will be running at full capacity giving us in total 130 TWh/year, which mean new solar, coal and gas will supply the remaining 30. We get following two equations for each price range:
    $$
      \frac{ \lambda  - (\beta_{\text{coal, min}}^C + \beta_{\text{coal}}^E \tau )}{\beta_{\text{coal, max}}^C - \beta_{\text{coal, min}}^C} G_{\text{coal, max}}+
      \frac{ \lambda  - (\beta_{\text{gas, min}}^C + \beta_{\text{gas}}^E \tau )}{\beta_{\text{gas, max}}^C - \beta_{\text{gas, min}}^C}  G_{\text{gas, max}} +
      G_{\text{new wind}}(\lambda)
      = 30,
    $$
    $$
    \beta_{\text{coal}}^E  \frac{ \lambda  - (\beta_{\text{coal, min}}^C + \beta_{\text{coal}}^E \tau )}{\beta_{\text{coal, max}}^C - \beta_{\text{coal, min}}^c} G_{\text{coal, max}}+
    \beta_{\text{gas}}^E  \frac{ \lambda  - (\beta_{\text{gas, min}}^C + \beta_{\text{gas}}^E \tau )}{\beta_{\text{gas, max}}^C - \beta_{\text{gas, min}}^c} G_{\text{gas, max}} = 0.8  \times 20000
    $$
    """)


@app.cell
def _(co2_emission_2a, data, sp):
    # assumed range (430, 480)
    _price, _tax = sp.symbols("x y")

    _beta_coal_min, _delta_coal, _emissions_coal, _production_capacity_coal = data.loc['Coal condensing', ['Variable cost min', 'Variable cost delta', 'CO2 emissions', 'Production capability']]
    _beta_gas_min, _delta_gas, _emissions_gas, _production_capacity_gas = data.loc['Natural gas', ['Variable cost min', 'Variable cost delta', 'CO2 emissions', 'Production capability']]

    _demand_eq = sp.Eq(
        _production_capacity_coal*(_price - (_beta_coal_min  + _emissions_coal * _tax ))/_delta_coal  +\
        _production_capacity_gas*(_price - (_beta_gas_min  + _emissions_gas * _tax ))/_delta_gas +\
        1/5 * (_price - 430),
        30
    )

    _emission_eq = sp.Eq(
        _emissions_coal*_production_capacity_coal*(_price - (_beta_coal_min  + _emissions_coal * _tax ))/_delta_coal +\
        _emissions_gas *_production_capacity_gas* (_price - (_beta_gas_min  + _emissions_gas * _tax ))/_delta_gas ,
        0.8 * co2_emission_2a * 1000
    )

    sol = sp.solve([_demand_eq, _emission_eq])

    _price = sol[_price]
    _tax = sol[_tax]

    # _production_capacity_coal*(_price - (_beta_coal_min  + _emissions_coal * _tax ))/_delta_coal, _production_capacity_gas*(_price - (_beta_gas_min  + _emissions_gas * _tax ))/_delta_gas, _price, _tax


@app.cell
def _(co2_emission_2a, data, sp):
    # assumed range (480, 630)
    _price, _tax = sp.symbols("x y")

    _beta_coal_min, _delta_coal, _emissions_coal, _production_capacity_coal = data.loc['Coal condensing', ['Variable cost min', 'Variable cost delta', 'CO2 emissions', 'Production capability']]
    _beta_gas_min, _delta_gas, _emissions_gas, _production_capacity_gas = data.loc['Natural gas', ['Variable cost min', 'Variable cost delta', 'CO2 emissions', 'Production capability']]

    _demand_eq = sp.Eq(
        _production_capacity_coal*(_price - (_beta_coal_min  + _emissions_coal * _tax ))/_delta_coal +\
        _production_capacity_gas*(_price - (_beta_gas_min  + _emissions_gas * _tax ))/_delta_gas +\
        1/15 * (_price - 330),
        30
    )

    _emission_eq = sp.Eq(
        _emissions_coal * _production_capacity_coal * (_price - (_beta_coal_min  + _emissions_coal * _tax ))/_delta_coal +\
        _emissions_gas * _production_capacity_gas * (_price - (_beta_gas_min  + _emissions_gas * _tax ))/_delta_gas,
        0.8 * co2_emission_2a * 1000
    )

    sol_2b = sp.solve([_demand_eq, _emission_eq])

    _price = sol_2b[_price]
    _tax = sol_2b[_tax]

    new_wind_2b = 1/15 * (_price - 330)

    # _production_capacity_coal*(_price - (_beta_coal_min  + _emissions_coal * _tax ))/_delta_coal, _production_capacity_gas*(_price - (_beta_gas_min  + _emissions_gas * _tax ))/_delta_gas, _price, _tax,_emissions_coal * _production_capacity_coal * (_price - (_beta_coal_min  + _emissions_coal * _tax ))/_delta_coal +\
        #     _emissions_gas * _production_capacity_gas * (_price - (_beta_gas_min  + _emissions_gas * _tax ))/_delta_gas,
    return new_wind_2b, sol_2b


@app.cell(hide_code=True)
def _(mo, new_wind_2b, sol_2b, sp):
    mo.md(rf"""
    Solving it in the range (430, 480) does not yield a solution within the assumed range. In the range (480, 630) we get

    $$
    \lambda = {sol_2b[sp.Symbol("x")]:.1f} \text{{ ¤/MWh}}
    $$

    $$
    \tau = {sol_2b[sp.Symbol("y")]:.3f} \text{{ ¤/kg}}.
    $$
    {new_wind_2b:.1f} TWh of new wind capacity will be built.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 2.c
    >Consider the system in five years and design a feebate system that will reduce the CO2 emissions by at least 20% compared to the existing system. Which power sources should be included in the feebate system and which CO2 fee should be paid for emissions?

    To find the parameters for the feebate system we solve the following equations:

    Demand and supply equation
    $$
    \frac{ \lambda  - (\beta_{\text{gas, min}}^C + \beta_{\text{gas}}^E \varphi - \rho)}{\beta_{\text{gas, max}}^C - \beta_{\text{gas, min}}^C} G_{\text{gas, max}} +
    \frac{ \lambda  - (\beta_{\text{coal, min}}^C + \beta_{\text{coal}}^E \varphi - \rho)}{\beta_{\text{coal, max}}^C - \beta_{\text{coal, min}}^C} G_{\text{coal, max}} + G_{\text{new wind}}(\lambda)= 30,
    $$
    """)


@app.cell
def _(mo):
    mo.md(r"""
    Feebate payout balance
    $$
        \varphi \big (\beta_{\text{gas}}^E  \frac{ \lambda  - (\beta_{\text{gas, min}}^C + \beta_{\text{gas}}^E \varphi - \rho)}{\beta_{\text{gas, max}}^C - \beta_{\text{gas, min}}^C} G_{\text{gas, max}}+ \beta_{\text{coal}}^E \frac{ \lambda  - (\beta_{\text{coal, min}}^C + \beta_{\text{coal}}^E \varphi - \rho)}{\beta_{\text{coal, max}}^C - \beta_{\text{coal, min}}^C}G_{\text{coal, max}} \big) \\ = \rho \big (\frac{ \lambda  - (\beta_{\text{gas, min}}^C + \beta_{\text{gas}}^E \varphi - \rho)}{\beta_{\text{gas, max}}^C - \beta_{\text{gas, min}}^C} G_{\text{gas, max}}+ \frac{ \lambda  - (\beta_{\text{coal, min}}^C + \beta_{\text{coal}}^E \varphi - \rho)}{\beta_{\text{coal, max}}^C - \beta_{\text{coal, min}}^C} G_{\text{coal, max}}\big),
    $$
    """)


@app.cell
def _(co2_emission_2a, data, pd, sp):
    _price, _fee, _rebate = sp.symbols("lambda phi rho", real=True)

    _coal = data.loc["Coal condensing"]
    _gas = data.loc["Natural gas"]
    _fossil_supply = []
    for _plant in (_coal, _gas):
        _net_min_cost = _plant["Variable cost min"] + _plant["CO2 emissions"] * _fee - _rebate
        _fossil_supply.append(
            _plant["Production capability"] * (_price - _net_min_cost) / _plant["Variable cost delta"]
        )

    _coal_supply, _gas_supply = _fossil_supply
    _fossil_total = _coal_supply + _gas_supply
    _emissions = _coal["CO2 emissions"] * _coal_supply + _gas["CO2 emissions"] * _gas_supply
    _emissions_target = sp.Rational(str(co2_emission_2a)) * sp.Rational(4, 5) * 1000

    _wind_segments = (
        (430, 480, (_price - 430) / 5),
        (480, 630, (_price - 330) / 15),
    )
    _rows = []
    for _lower, _upper, _wind_supply in _wind_segments:
        _equations = (
            sp.Eq(_fossil_total + _wind_supply, 30),
            sp.Eq(_fee * _emissions, _rebate * _fossil_total),
            sp.Eq(_emissions, _emissions_target),
        )
        for _solution in sp.solve(_equations, (_price, _fee, _rebate), dict=True):
            _p, _f, _r = (_solution[_symbol] for _symbol in (_price, _fee, _rebate))
            _gc = _coal_supply.subs(_solution)
            _gg = _gas_supply.subs(_solution)

            if (_lower <= float(_p)  <= _upper): # check price assumption
                _rows.append({
                    "Price (¤/MWh)": float(_p),
                    "CO₂ fee (¤/kg)": float(_f),
                    "Payback (¤/MWh)": float(_r),
                    "Coal (TWh/year)": float(_gc),
                    "Gas (TWh/year)": float(_gg),
                    "New wind (TWh/year)": float(_wind_supply.subs(_solution)),
                    "CO₂ (Mt/year)": float(_emissions.subs(_solution) / 1000),
                })

    feebate_2c = pd.DataFrame(_rows)
    return (feebate_2c,)


@app.cell(hide_code=True)
def _(feebate_2c, mo):
    mo.md(rf'''
    {mo.md(r"""
    Emissions
    $$
    \beta_{\text{coal}}^E  \frac{ \lambda  - (\beta_{\text{coal, min}}^C + \beta_{\text{coal}}^E \varphi - \rho)}{\beta_{\text{coal, max}}^C - \beta_{\text{coal, min}}^C} G_{\text{coal, max}}+ \beta_{\text{gas}}^E  \frac{ \lambda  - (\beta_{\text{gas, min}}^C + \beta_{\text{gas}}^E \varphi - \rho)}{\beta_{\text{gas, max}}^C - \beta_{\text{gas, min}}^C} G_{\text{gas, max}} = 0.8  \times 20000
    $$
    """)}

    We get a solution in the (430, 480) range: 
    $$
        \lambda = {feebate_2c['Price (¤/MWh)'].item():.3f} \text{{ ¤/MWh}}
    $$
    $$
        \rho = {feebate_2c['Payback (¤/MWh)'].item():.3f} \text{{ ¤/MWh}}
    $$
    $$
        \varphi = {feebate_2c['CO₂ fee (¤/kg)'].item():.3f} \text{{ ¤/kg}}
    $$

    {feebate_2c['New wind (TWh/year)'].item():.1f} TWh of new anual wind capacity will be built.
    ''')


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 2.d
    >Consider the system in five years and assume that Land would introduce a system of renewable
    auctions for new wind power. The accepted bids will receive a fixed electricity price for the economic life of the wind power plant. The fixed price will be equal to the bid price of the last accepted bid. The difference between the fixed price and the electricity price will be paid for/received by the Landish state. How much new wind power must be procured in the auction in order to reduce the CO2 emissions by at least 20% compared to the existing system?

    We start by solving for the market electricity price by considering the emission limitation:
    $$
        \beta_{\text{coal}}^E  \frac{ \lambda  - \beta_{\text{coal, min}}^C }{\beta_{\text{coal, max}}^C - \beta_{\text{coal, min}}^C} G_{\text{coal, max}} = 0.8  \times 20000
    $$
    """)


@app.cell
def _(co2_emission_2a, data):
    _coal = data.loc["Coal condensing"]
    price_2d = (0.8 * co2_emission_2a * 1000 / (_coal['CO2 emissions'] * _coal["Production capability"] ) )  * _coal["Variable cost delta"] + _coal["Variable cost min"]

    coal_prod_2d = (_coal["Production capability"] )  * (price_2d - _coal["Variable cost min"])/ _coal["Variable cost delta"] 

    fixed_price = 300 + 15 * 14 + 30
    return coal_prod_2d, price_2d


@app.cell(hide_code=True)
def _(coal_prod_2d, mo, price_2d):
    mo.md(rf"""
    Solving this equation, we get $\lambda = {price_2d} \text{{ ¤/MWh}}.$
    At this price, the already installed capacity will supply {130 + coal_prod_2d} TWh/year. This means that the renewable auction have to supply 
    {160 - 146} TWh/year. The minimum fixed price where this will happen is at 540 ¤/MWh (by using the investment cost function, see question 2b).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 2.e
    > Consider the system in five years and assume that Land would introduce green certificates for
    wind power. Which quota should be set for the consumers in Land in order to reduce the CO2 emissions
    by at least 20% compared to the existing system. Which penalty fee must be set for consumers who do
    not have sufficient certificates?

    This can be solved by considering the values from the previous question. We know that the electricity price will be $\lambda = 380$ ¤/MWh and that at this price we are a deficit of 14 TWh/year, to cover this using green cerificates we do the following
    1. Set the green certificate quota to $\frac{10 + 14}{160} = 0.15 = 15$% (10 TWh from the previously installed wind and 14 TWh from new wind)
    2. Set the price of the green certificate to 540 - 380 = 160 ¤/MWh, making the wind investments profitable.
    3. The penalty fee must be greater than 160 ¤/MWh.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 2.f
    > Consider the system in five years and assume that Land would introduce eco-labelled electricity, which includes all renewable generation, nuclear power and natural gas. How large much the demand for ecolabelled electricity be in order to reduce the CO2 emissions by at least 20% compared to the existing system? How much extra much the environmentally conscious consumers be willing to pay for ecolabelled electricity compared to grey electricity?
    """)


@app.cell
def _(mo):
    mo.md(r"""
    To get the grey electricty ($\lambda_g$) price and eco-friendly electricity ($\lambda_r$) price we solve the following equations in the following price ranges:
    1. $\lambda_r$ in the range (430, 480) and $\lambda_g$ in the range (300, 400)
    2. $\lambda_r$ in the range (480, 630) and $\lambda_g$ in the range (300, 400)

    $$
      \frac{ \lambda_g  - \beta_{\text{coal, min}}^C}{\beta_{\text{coal, max}}^C - \beta_{\text{coal, min}}^C}  G_{\text{coal, max}} +
      \frac{ \lambda_r  - \beta_{\text{gas, min}}^C}{\beta_{\text{gas, max}}^C - \beta_{\text{gas, min}}^C}  G_{\text{gas, max}} +
      G_{\text{new wind}}(\lambda_r)
      = 30,
    $$
    $$
    \beta_{\text{coal}}^E  \frac{ \lambda_g - \beta_{\text{coal, min}}^C }{\beta_{\text{coal, max}}^C - \beta_{\text{coal, min}}^c} G_{\text{coal, max}}+
    \beta_{\text{gas}}^E  \frac{ \lambda_r  - \beta_{\text{gas, min}}^C}{\beta_{\text{gas, max}}^C - \beta_{\text{gas, min}}^c} G_{\text{gas, max}} = 0.8  \times 20000,
    $$
    """)


@app.cell
def _(co2_emission_2a, data, sp):
    _grey_price, _eco_price = sp.symbols("lambda_g lambda_r", real=True)

    _coal = data.loc["Coal condensing"]

    _gas = data.loc["Natural gas"]

    _coal_min, _coal_max, _coal_delta, _coal_capacity, _coal_emissions = _coal[["Variable cost min", "Variable cost max", 
                                                                                "Variable cost delta", "Production capability", "CO2 emissions"]]
    _gas_min, _gas_max, _gas_delta, _gas_capacity, _gas_emissions = _gas[["Variable cost min", "Variable cost max", 
                                                                          "Variable cost delta", "Production capability", "CO2 emissions"]]

    _coal_supply = _coal_capacity * (_grey_price - _coal_min) / _coal_delta
    _gas_supply = _gas_capacity * (_eco_price - _gas_min) / _gas_delta


    _existing_eco_supply = int(
        data.loc[["Wind power", "Hydro power", "Nuclear power"], "Production capability"].sum()
    )
    _emissions_target = 0.8 * co2_emission_2a * 1000

    _emissions_eq = sp.Eq(
        _coal_emissions * _coal_supply + _gas_emissions * _gas_supply,
        _emissions_target,
    )

    _wind_segments = (
        (430, 480, (_eco_price - 430) / 5),
        (480, 630, (_eco_price - 330) / 15),
    )
    _solutions = []
    for _wind_min, _wind_max, _wind_supply in _wind_segments:
        _supply_eq = sp.Eq(
             _coal_supply + _gas_supply + _wind_supply,
            30,
        )
        for _solution in sp.solve((_supply_eq, _emissions_eq), (_grey_price, _eco_price), dict=True):

            _grey = _solution[_grey_price]
            _eco = _solution[_eco_price]

            if (_wind_min <= _eco and _eco <= _wind_max) and (300 <= _grey and _grey <= 400):

                # print("valid range", (_wind_min, _wind_max))
    
                _eco_demand = (130 + _gas_supply + _wind_supply).subs(_solution)
                _new_wind = _wind_supply.subs(_solution)
                _result = (_grey, _eco, _eco_demand, _eco - _grey, _new_wind)
                if _result not in _solutions:
                    _solutions.append(_result)

    ((grey_price_2f, eco_price_2f, eco_demand_2f, eco_premium_2f, new_wind_2f),) = _solutions
    return (
        eco_demand_2f,
        eco_premium_2f,
        eco_price_2f,
        grey_price_2f,
        new_wind_2f,
    )


@app.cell(hide_code=True)
def _(eco_demand_2f, eco_price_2f, grey_price_2f, mo, new_wind_2f):
    mo.md(rf"""
    We get one valid solution in the range (480, 630). The price of the eco-friendly electricity need to be $\lambda_r = {eco_price_2f:.2f}$ and the grey electricty $\lambda_g = {grey_price_2f:.2f}$. The demand for eco-friendly electricity need be {eco_demand_2f:.2f} TWh/year, which is {round(eco_demand_2f / 160, 2) * 100} % of total demand (high).

    New wind generation is {new_wind_2f:.1f} TWh/year.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 2.g and 2.h
    > Compile the results of questions b–f in a table showing the electricity price, other state or consumer costs or income (such as the income of the CO2 tax) and the amount of new wind power that
    would be built.

    >Which of the alternatives above would you recommend in order to reduce the CO2 emissions in
    Land?
    """)


@app.cell(hide_code=True)
def _(
    co2_emission_2a,
    eco_premium_2f,
    eco_price_2f,
    feebate_2c,
    grey_price_2f,
    mo,
    new_wind_2b,
    new_wind_2f,
    price_2d,
    sol_2b,
    sp,
):
    _tax_rate = sol_2b[sp.Symbol("y")]
    _taxed_emissions_mt = 0.8 * co2_emission_2a
    _tax_revenue_billion = _tax_rate * _taxed_emissions_mt  # 1 Mt = 1 billion kg

    _auction_fixed_price = 540  # ¤/MWh
    _auction_wind_twh = 14  # TWh/year
    _auction_payment_billion = (_auction_fixed_price - price_2d) * _auction_wind_twh / 1000

    mo.md(rf"""
    | Part and policy | Electricity price (¤/MWh) | Other state or consumer costs or income | New wind (TWh/year) |
    | --- | ---: | --- | ---: |
    | 2.b CO₂ tax | {sol_2b[sp.Symbol("x")]:.1f} | CO₂ tax rate of {sol_2b[sp.Symbol("y")]:.3f} ¤/kg. Annual state tax revenue of {_tax_revenue_billion:.2f} billion ¤ | {new_wind_2b:.1f} | 
    | 2.c Feebate | {feebate_2c["Price (¤/MWh)"].item():.3f} | CO₂ fee of {feebate_2c["CO₂ fee (¤/kg)"].item():.3f} ¤/kg and rebate of {feebate_2c["Payback (¤/MWh)"].item():.3f} ¤/MWh for participating generators | {feebate_2c["New wind (TWh/year)"].item():.1f} |
    | 2.d Renewable auction | {price_2d:.0f} | Fixed auction price of {_auction_fixed_price} ¤/MWh. Annual state payment of {_auction_payment_billion:.2f} billion ¤ to auction winners | {_auction_wind_twh} |
    | 2.e Green certificates | 380 | Consumer quota of 15%, certificate price of 160 ¤ per certificate, and penalty above 160 ¤ per missing certificate | 14 |
    | 2.f Eco-labelled electricity | {grey_price_2f:.0f} (grey), {eco_price_2f:.0f} (eco-labelled) | Eco-labelled consumers pay a premium of {eco_premium_2f:.0f} ¤/MWh, and demand would need to be 92 % of total demand | {new_wind_2f:.1f}  |
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Suggestion:** Green certificates.

    I would choose green certificates for Land because they reduce CO2 emissions by 20% without requiring state financing. A quota of 15% means that 14 TWh/year of new wind power will be built. The cost is shared by all consumers and adds 24 ¤/MWh to the electricity price on average. One drawback is that consumers also pay for certificates from existing wind power. I would still choose green certificates because the quota creates demand for new wind power even if few consumers are willing to pay extra for eco-labelled electricity.
    """)


if __name__ == "__main__":
    app.run()
