import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO


csv_paises = """pais,indicador,valor,unidade,ano,fonte
Estados Unidos,Investimento_privado_IA,109.1,USDbilhoes,2024,Stanford_AI_Index_2025
China,Investimento_privado_IA,9.3,USDbilhoes,2024,Stanford_AI_Index_2025
Reino Unido,Investimento_privado_IA,4.5,USDbilhoes,2024,Stanford_AI_Index_2025
Suecia,Investimento_privado_IA,4.34,USDbilhoes,2024,Stanford_AI_Index_2025
Canada,Investimento_privado_IA,2.89,USDbilhoes,2024,Stanford_AI_Index_2025
Franca,Investimento_privado_IA,2.62,USDbilhoes,2024,Stanford_AI_Index_2025
"""

csv_ferramentas = """ferramenta,empresa,usuarios_milhoes,tipo_usuario,market_share_percent,contexto_market_share,ano,fonte
ChatGPT,OpenAI,1100,usuarios_mensais_estimados,46.4,assistentes_IA_app,2026,Sensor_Tower_TechCrunch
Gemini,Google,662,usuarios_mensais_estimados,27.7,assistentes_IA_app,2026,Sensor_Tower_TechCrunch
Claude,Anthropic,245,usuarios_mensais_estimados,10.3,assistentes_IA_app,2026,Sensor_Tower_TechCrunch
Microsoft Copilot,Microsoft,218,usuarios_ativos_estimados,1.3,trafego_web_chatbots_IA,2025,Business_of_Apps_Similarweb
Perplexity,Perplexity_AI,100,usuarios_mensais_produtos,1.3,trafego_web_chatbots_IA,2026,Sacra_Financial_Times
Midjourney,Midjourney,21,usuarios_registrados_discord,25.0,mercado_geradores_imagem_estimado,2025,AIPRM_DemandSage
Meta AI,Meta,1000,usuarios_mensais,5.0,assistentes_IA_app_estimado_menor_que_5,2025,CNBC
"""

csv_ambiental = """indicador,categoria,valor,unidade,ano,fonte
Data_centers_consumo_global,Consumo_eletricidade_data_centers,415,TWh,2024,IEA_Energy_and_AI
Data_centers_consumo_global,Consumo_eletricidade_data_centers,485,TWh,2025,IEA_Key_Questions_Energy_AI
Data_centers_consumo_global,Consumo_eletricidade_data_centers,950,TWh,2030,IEA_Key_Questions_Energy_AI
Data_centers_consumo_global,Consumo_eletricidade_data_centers,1200,TWh,2035,IEA_Energy_and_AI
"""


df_paises = pd.read_csv(StringIO(csv_paises))
df_ferramentas = pd.read_csv(StringIO(csv_ferramentas))
df_ambiental = pd.read_csv(StringIO(csv_ambiental))

plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(3, 1, figsize=(13, 18))
fig.suptitle(
    "Analise de Dados: Uso crescente das IAs e impacto ambiental",
    fontsize=18,
    fontweight="bold",
)

# Grafico 1
df_invest = df_paises.sort_values("valor", ascending=True)
axes[0].barh(df_invest["pais"], df_invest["valor"], color="#2F6BFF")
axes[0].set_title("Investimento privado em IA por pais - 2024", fontsize=14, fontweight="bold")
axes[0].set_xlabel("US$ bilhoes")
axes[0].set_ylabel("Pais")
for i, value in enumerate(df_invest["valor"]):
    axes[0].text(value + 1, i, f"{value:.2f}", va="center", fontsize=10)

# Grafico 2
df_users = df_ferramentas.sort_values("usuarios_milhoes", ascending=False)
axes[1].bar(df_users["ferramenta"], df_users["usuarios_milhoes"], color="#18A558")
axes[1].set_title("Adocao global das principais ferramentas de IA", fontsize=14, fontweight="bold")
axes[1].set_xlabel("Ferramenta")
axes[1].set_ylabel("Usuarios em milhoes")
axes[1].tick_params(axis="x", rotation=30)
for i, value in enumerate(df_users["usuarios_milhoes"]):
    axes[1].text(i, value + 25, f"{value:.0f}M", ha="center", fontsize=10)

# Grafico 3
df_twh = df_ambiental.sort_values("ano")
axes[2].plot(df_twh["ano"], df_twh["valor"], marker="o", linewidth=3, color="#D94F04")
axes[2].set_title("Consumo global de eletricidade de data centers", fontsize=14, fontweight="bold")
axes[2].set_xlabel("Ano")
axes[2].set_ylabel("Consumo em TWh")
axes[2].set_xticks(df_twh["ano"])
for x, y in zip(df_twh["ano"], df_twh["valor"]):
    axes[2].text(x, y + 25, f"{y:.0f} TWh", ha="center", fontsize=10)

plt.tight_layout(rect=[0, 0, 1, 0.97])
plt.savefig("/workspace/graficos_ia_impacto_ambiental.png", dpi=200, bbox_inches="tight")
plt.close()
