import marimo

__generated_with = "0.26.0"
app = marimo.App(width="full", layout_file="layouts/problem3.slides.json")


@app.cell
def _():
    import marimo as mo


    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Problem 3 - Monte carlo simulation

    ### Input / data
    * Mark is split into East and West
    * Transmission capacity: 1500 MW
    * All wind capacity is located in West

    We start with finding the inverse of the duration curves.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Total load

    $$
    \tilde{F}_{\text{Dtot}}^{-1}(u) =
    \begin{cases}
    5000 - 10000u & 0 \leq u \leq 0.1 \\
    2000 + \dfrac{2000}{0.9}(1-u) & 0.1 < u \leq 1
    \end{cases}
    $$

    Available wind power

    $$
    \tilde{F}_{\bar{W}}^{-1}(u) =
    \begin{cases}
    500 - 1500u & 0 \leq u \leq 0.1 \\
    400 - 500u & 0.1 < u \leq 0.4 \\
    \dfrac{1000}{3}(1-u) & 0.4 < u \leq 1
    \end{cases}
    $$

    Load distribution

    $$\tilde{F}^{-1}_C(u) = 0.3 - (0.3 - 0.2)u, \text{ } u \in [0,1]$$

    Thermal power generation capacity
    $$
     \tilde{F}_T^{-1}(u)
        = \begin{cases}
          \hat{G}_g & 0 \leq u < p_g \\
            0 &  p_g \leq u \leq 1
     \end{cases}
     $$
    """)


@app.cell
def _():
    def inverse_load(u):
        if 0 <= u <= 0.1:
            return 5000 - 10_000 * u
        else:
            return 2000 + (2000 / 0.9) * (1 - u)

    def inverse_duration_wind(u):
        if 0 <= u <= 0.1:
            return 500 - 1500 * u
        elif 0.1 < u <= 0.4:
            return 400 - 500 * u
        else:
            return (1000 / 3) * (1 - u)

    def inverse_duration_thermal(u, p_g, G_hat):
        if 0 <= u and u < p_g:
           return float(G_hat)
        else:
            return 0.0

    def inverse_duration_load_coefficient(u):
        return 0.3 - (0.3 - 0.2) * u

    return (
        inverse_duration_load_coefficient,
        inverse_duration_thermal,
        inverse_duration_wind,
        inverse_load,
    )


@app.cell
def _():
    import pandas as pd

    thermal_power_plants = pd.DataFrame({
        "Plant": range(1, 11),
        "Name": [
            "Strålinge I", "Strålinge II", "Flisinge", "Viken", "Röksta",
            "Verket", "Sund", "Sotinge", "Stad", "Hamn",
        ],
        "Area": ["East", "East", "West", "East", "West", "West", "East", "East", "West", "East"],
        "Installed capacity [MW]": [1200, 1200, 400, 400, 500, 300, 300, 400, 350, 300],
        "Availability [%]": [95] * 10,
        "Variable cost [x/MWh]": [100, 110, 240, 280, 300, 330, 350, 390, 440, 500],
        "CO2 emissions [kg/MWh]": [0, 0, 0, 940, 980, 0, 550, 1000, 500, 700],
    })

    scenarios = pd.DataFrame({
        "Scenario": range(1, 6),
        "Wind power": [0.977, 0.445, 0.470, 0.312, 0.050],
        "Plant 1": [0.089, 0.562, 0.683, 0.023, 0.652],
        "Plant 2": [0.479, 0.364, 0.879, 0.249, 0.996],
        "Plant 3": [0.988, 0.694, 0.683, 0.211, 0.463],
        "Plant 4": [0.198, 0.923, 0.520, 0.203, 0.372],
        "Plant 5": [0.912, 0.031, 0.467, 0.671, 0.662],
        "Plant 6": [0.558, 0.121, 0.257, 0.742, 0.674],
        "Plant 7": [0.783, 0.232, 0.508, 0.855, 0.598],
        "Plant 8": [0.302, 0.643, 0.574, 0.084, 0.588],
        "Plant 9": [0.397, 0.236, 0.490, 0.170, 0.097],
        "Plant 10": [0.296, 0.967, 0.207, 0.976, 0.997],
        "Total load": [0.219, 0.894, 0.149, 0.451, 0.002],
        "Load distribution coefficient": [0.413, 0.048, 0.047, 0.940, 0.458],
    }).set_index("Scenario")


    # thermal_power_plants, scenarios
    return pd, scenarios, thermal_power_plants


@app.cell
def _(
    inverse_duration_load_coefficient,
    inverse_duration_thermal,
    inverse_duration_wind,
    inverse_load,
    pd,
    scenarios,
    thermal_power_plants,
):
    data = pd.DataFrame(columns=['Scenario' ]).set_index('Scenario')


    data['Wind power generation'] = scenarios['Wind power'].apply(inverse_duration_wind)

    cols = scenarios.iloc[:, 1:11].columns

    data[cols] = None

    for _j,_scenario in scenarios.iloc[:, 1:11].iterrows():
        vals = []
        for _i, u in enumerate(_scenario):  
            G_hat ,p_g = thermal_power_plants.loc[_i, ["Installed capacity [MW]", "Availability [%]"]] 
            p_g /= 100

            vals.append(inverse_duration_thermal(u, p_g, G_hat))
        data.loc[_j, cols] = vals 


    data['Total load'] = scenarios['Total load'].apply(inverse_load)

    data['Load distribution coefficient'] = scenarios['Load distribution coefficient'].apply(inverse_duration_load_coefficient)

    # data
    return cols, data


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 3.a
    > Use the random values in table 5 to generate five scenarios for the electricity market in Mark.
    Show how the total operation cost is computed in these scenarios and estimate the expected total operation cost. Moreover, show how it is determined if load shedding is necessary or not in these scenarios
    and estimate the loss of load probability.

    We start by describing how TOC and LOLO are computed for each scenario.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The simulation follows this procedure for each scenario:
    1. Compute area load/demand
        * $D^\text{{West}} = C D^\text{{tot}}$ MW
        * $D^\text{{East}} = (1-C) D^\text{{tot}}$  MW
    2. Allocate wind
       * Wind generation = min($D^\text{{West}}$, available wind)
       * Decrease the West demand with wind generation
       * If wind export is possible: (West demand = 0 and available wind and transmission is ok)
           * Increase wind generation by: min(unused wind, remaining East demand, available transmission capacity)
           * Decrease East demand with same amount
           * Increase transmission (positive for West export, negative for East export)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    3. Iterate thermal power plants starting with the cheapest
       * Power plant generation = min($D^\text{{Area}}$, available capacity)
       * Decrease the area demand with generation
       * If export is possible: (area demand = 0 and available capacity and transmission is ok)
           * Increase power plant generation by: min($D^\text{{Export area}}$, available capacity )
           * Decrease export area demand with same amount
           * Increase transmission (positive for West export, negative for East export)
       * Increase TOC by: variable cost $\times$ total generation
    4. If West demand > 0 or East demand > 0 after the steps above we get **load shedding**
        * Set LOLO = 1
    """)


@app.cell
def _(cols, pd, thermal_power_plants):
    def simulation(data, max_transmission=1500):
        # # Model parameters
        # max_transmission = 600 # MW

        output = pd.DataFrame(columns=['Scenario', 'TOC', 'ENS', 'Transmission']).set_index('Scenario')

        output[cols] = None

        for _i,_scenario in data.iterrows():

            # print(f"Scenario = {_i}")

            C = _scenario['Load distribution coefficient']
            total_load = _scenario['Total load']

            # load in each area
            east_load = (1-C) * total_load
            west_load = C * total_load

            output.loc[_i, 'East load'] = east_load
            output.loc[_i, 'West load'] = west_load

            west_generation = 0
            east_generation = 0
            TOC = 0
            transmission = 0

            # Wind (in the West)
            production = min(west_load, _scenario['Wind power generation'])
            west_load -= production
            TOC += 0  

            # we can export
            export_production = 0
            if west_load == 0 and _scenario['Wind power generation'] - production > 0 and abs(transmission) < max_transmission:
                export_production = min(east_load, _scenario['Wind power generation'] - production, max_transmission - abs(transmission))
                east_load -= export_production
                transmission += export_production

            wind_generation = production + export_production
            west_generation += wind_generation

            _vals = []
            for _j, power_plant_production in enumerate(_scenario[1:11]):  

                area, cost = thermal_power_plants.loc[_j, ["Area", "Variable cost [x/MWh]"]]

                if area == "East":
        
                    production = min(east_load, power_plant_production)
        
                    east_load -= production
    
                    export_production = 0
                    if east_load == 0 and power_plant_production - production > 0 and abs(transmission) < max_transmission and west_load > 0:
                        #print('we are exporting from north to south')
            
                        export_production = min(west_load, power_plant_production - production, max_transmission - abs(transmission))
                        west_load -= export_production
                        transmission-= export_production
            

                    TOC += (production + export_production ) * cost
                    _vals.append(production + export_production)
                    east_generation += production + export_production
                else:

                    production = min(west_load, power_plant_production)

                    west_load -= production
    
                    export_production = 0
        
                    if west_load == 0 and power_plant_production - production > 0 and abs(transmission) < max_transmission and east_load > 0:
            
                        #print('we are exporting from west to east')
                        export_production = min(east_load, power_plant_production - production, max_transmission - abs(transmission))
                        east_load -= export_production
                        transmission += export_production
    
                    TOC += (production + export_production ) * cost
                    _vals.append(production + export_production)
                    west_generation += production + export_production

            output.loc[_i, cols] = _vals 
            output.loc[_i, 'TOC'] = TOC

            output.loc[_i, 'Wind generation'] = wind_generation
            output.loc[_i, 'West generation'] = west_generation 
            output.loc[_i, 'East generation'] = east_generation

            LOLO = (east_load > 0) or (west_load > 0)

            output.loc[_i, 'LOLO'] = LOLO
            output.loc[_i, 'ENS'] = east_load + west_load 
            output.loc[_i, 'Transmission'] = transmission 
        return output

    return (simulation,)


@app.cell
def _(data, simulation):
    output1 = simulation(data, max_transmission=1500)
    return (output1,)


@app.cell(hide_code=True)
def _(ELOLO1, ETOC1, mo, output1):
    mo.md(rf"""
    Results from the simulation based on the 5 given scenarios (max transmission = 1500 MW): 

    {mo.as_html(output1.iloc[:, :10]).style({"zoom": "70%", "width": "fit-content"})} 
    {mo.as_html(output1.iloc[:, 10:]).style({"zoom": "70%", "width": "fit-content"})} 

    * ETOC = {round(ETOC1, 3)} ¤/h = {round(ETOC1 * 365 * 24 / 1e9, 3)} bn ¤ /year
    * LOLP = {ELOLO1 * 100} %
    """)


@app.cell
def _(output1):
    ETOC1 = output1['TOC'].mean()
    ELOLO1 = output1['LOLO'].mean()
    return ELOLO1, ETOC1


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### 3.b
    > Perform a Monte Carlo simulation with 100 scenarios. Present the results of the scenarios in a table that shows the input values (i.e., available generation capacity in each power plant as well as the total load), the total operation cost and loss of load occurrence for each scenario. What are the estimates of the expected total operation cost and loss of load probability respectively?
    """)


@app.cell
def _(pd, scenarios):
    import numpy as np

    rng = np.random.default_rng(seed=1904)

    scenarios2 = pd.DataFrame(columns=scenarios.columns, data=rng.random((100, 13)))

    scenarios2["Scenario"] = range(1, 101)

    scenarios2 = scenarios2.set_index("Scenario")

    scenarios2.to_excel("./assignment_1/3b_random_values.xlsx")
    return np, scenarios2


@app.cell(hide_code=True)
def _(data2, mo, scenarios2):
    mo.md(rf"""
    The values for the 100 scenarios was generated by `numpy` using `seed = 1904`. The table below shows a subset of the values from the 5 first scenarios.
    {mo.as_html(scenarios2.iloc[:5, :5])}

    After applying the inverse duration curves: 
    {mo.as_html(data2.iloc[:5, :5])}
    """)


@app.cell
def _(
    inverse_duration_load_coefficient,
    inverse_duration_thermal,
    inverse_duration_wind,
    inverse_load,
    pd,
    scenarios,
    scenarios2,
    thermal_power_plants,
):
    data2 = pd.DataFrame(columns=['Scenario']).set_index('Scenario')

    data2['Wind power generation'] = scenarios2['Wind power'].apply(inverse_duration_wind)

    _cols = scenarios.iloc[:, 1:11].columns

    data2[_cols] = None

    for _j,_scenario in scenarios2.iloc[:, 1:11].iterrows():
        _vals = []
        for _i, _u in enumerate(_scenario):  
            _G_hat ,_p_g = thermal_power_plants.loc[_i, ["Installed capacity [MW]", "Availability [%]"]] 
            _p_g /= 100

            _vals.append(inverse_duration_thermal(_u, _p_g, _G_hat))
        data2.loc[_j, _cols] = _vals 


    data2['Total load'] = scenarios2['Total load'].apply(inverse_load)

    data2['Load distribution coefficient'] = scenarios2['Load distribution coefficient'].apply(inverse_duration_load_coefficient)

    data2.to_excel("./assignment_1/3b_input.xlsx")
    return (data2,)


@app.cell
def _(data2, simulation):
    output2 = simulation(data2, max_transmission=1500)

    output2.to_excel("./assignment_1/3b_output.xlsx")
    return (output2,)


@app.cell
def _(output2):
    ETOC2 = output2['TOC'].mean()
    ELOLO2 = output2['LOLO'].mean()
    return ELOLO2, ETOC2


@app.cell(hide_code=True)
def _(ELOLO2, ETOC2, mo):
    mo.md(rf"""
    After running the simulation we get
    * ETOC = {round(ETOC2, 3)} ¤/h = {round(ETOC2 * 365 * 24 / 1e9, 3)} bn ¤ /year
    * LOLP = {ELOLO2 * 100} %
    """)


@app.cell(hide_code=True)
def _(co2, mo):
    mo.md(rf"""
    ### 3.c
    > Is it possible to determine which power plants in Mark that causes the largest expected emissions from 100 samples?

    To do this, we start by calculating the emssions for each power plant in the simulations. For scenario i and power plant j:
    $$
        \text{{CO2 emissions}}_{{i,j}} = G_{{i,j}} \beta^E_j,
    $$
    where $G_{{i,j}}$ is the generation of power plant j in scenario i and $\beta^E_j$ is the emissions for power plant j. Values from the first 5 scenarios from the first 5 power plants are shown in the table below.

    {mo.as_html(co2.iloc[:5, :5])}
    """)


@app.cell
def _(cols, output2, pd, thermal_power_plants):
    co2 = pd.DataFrame(columns=["Scenario"]).set_index("Scenario")

    co2[cols] = None

    for _j,_scenario in output2.loc[:,cols].iterrows():
        _vals = []
        for _i, _generation in enumerate(_scenario):  
            _co2_emissions = thermal_power_plants.loc[_i, "CO2 emissions [kg/MWh]"] 
            _vals.append(_generation * _co2_emissions )
        co2.loc[_j, cols] = _vals  
    return (co2,)


@app.cell
def _(co2, np, pd):
    _matrices = {}
    for _scenario, _emissions in co2.iterrows():
        _values = _emissions.to_numpy(dtype=float)
        _matrices[_scenario] = pd.DataFrame(
            np.subtract.outer(_values, _values),
            index=co2.columns,
            columns=co2.columns,
        )

    emission_differences = pd.concat(_matrices, names=["Scenario", "Plant"])
    return (emission_differences,)


@app.cell(hide_code=True)
def _(mean_emission_differences, mo):
    mo.md(rf"""
    From this we can calculate the difference in emissions between all power plants for all scenarios: 
    $$
        \Delta \text{{Emissions}}_{{m,i,j}} = G_{{m,i}} \beta^E_i  - G_{{m,j}} \beta^E_j,
    $$
    where $m$ is the scenario, and $i$ and $j$ represents power plants. The mean difference over the simulations between all power plants can be found in the table below:

    {mo.as_html(mean_emission_differences).style({"zoom": "60%", "width": "fit-content"})}
    """)


@app.cell
def _(emission_differences):
    mean_emission_differences = emission_differences.groupby(level="Plant", sort=False, as_index=True).mean().round(1)
    # mean_emission_differences
    return (mean_emission_differences,)


@app.cell(hide_code=True)
def _(mo, plant5_confidence_intervals):
    mo.md(rf"""
    We see that Power plant 5 is on average the largest polluter, but to determine if this power plant causes the largest expected emissions we have to calculate confidence intervals for each difference:

    {mo.as_html(plant5_confidence_intervals)}

    We see that the confidence interval for Plant 4 includes 0, this means that we **can not determine which power plant that causes the largest expected emissions.**
    """)


@app.cell
def _(emission_differences, np, pd):
    _plant5_differences = emission_differences.xs("Plant 5", level="Plant").drop(columns="Plant 5")
    _mean_difference = _plant5_differences.mean()
    _margin = 1.96 * _plant5_differences.std(ddof=1) / np.sqrt(len(_plant5_differences))

    plant5_confidence_intervals = pd.DataFrame({
        "Mean difference [kg/h]": _mean_difference,
        "95% lower [kg/h]": _mean_difference - _margin,
        "95% upper [kg/h]": _mean_difference + _margin,
    }).rename_axis("Plant").round(1)
    return (plant5_confidence_intervals,)


if __name__ == "__main__":
    app.run()
