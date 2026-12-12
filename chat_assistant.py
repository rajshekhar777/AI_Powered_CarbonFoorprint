# ✅ AI Chat Assistant Integration for Streamlit App (Updated for openai>=1.0.0)

import streamlit as st
import openai
import pandas as pd
from openai import AzureOpenAI

# Set Azure OpenAI config
AZURE_API_KEY = "9DUJj5JczBLwoU0ZddS6OrXEgtMjpfzJE6uXRHccA7lgoCOgYpimJQQJ99BCACL93NaXJ3w3AAABACOGMJld"
AZURE_API_BASE = "https://openai-aiattack-msa-000518-australiaeast-edgex-00.openai.azure.com/"
AZURE_DEPLOYMENT = "gpt-35-turbo"
AZURE_API_VERSION = "2023-05-15"

client = AzureOpenAI(
    api_key=AZURE_API_KEY,
    api_version=AZURE_API_VERSION,
    azure_endpoint=AZURE_API_BASE
)

def run_chat_assistant():
    st.header("🤖 AI Chat Assistant")

    # Initialize chat history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
        intro_message = (
            "<div style='padding: 1rem; background-color: #f0f2f6; border-radius: 10px;'>"
            "<b>Hello! I'm your AI-powered sustainability assistant. 🌍</b><br><br>"
            "You've uploaded operational data — I can analyze it and give you actionable insights.<br><br>"
            "<b>Here are some things you can ask me:</b>"
            "<ul style='margin-top: 0.5rem;'>"
            "<li>📈 What’s the trend of CO2 emissions over time?</li>"
            "<li>⚡ How efficient is energy use compared to production volume?</li>"
            "<li>🚰 Are maintenance hours affecting carbon output?</li>"
            "<li>♻️ How can I reduce waste based on raw material usage?</li>"
            "<li>🌡 What days had unusually high temperatures or fuel consumption?</li>"
            "<li>📊 Give me a summary of emissions by source.</li>"
            "<li>🔍 Which metrics are underperforming in my plant data?</li>"
            "<li>🗕 What time periods are least efficient in terms of energy?</li>"
            "</ul></div>"
        )
        st.session_state.chat_history.append({"role": "assistant", "content": intro_message})

    # Display chat history once
    for msg in st.session_state.chat_history:
        role = "👤 You" if msg["role"] == "user" else "🤖 Assistant"
        if msg["role"] == "assistant" and msg["content"].startswith("<div"):
            st.markdown(msg["content"], unsafe_allow_html=True)
        else:
            st.markdown(f"**{role}:** {msg['content']}")

    # Chat input
    user_input = st.chat_input("Ask me anything about your plant data...")

    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})

        with st.spinner("Thinking..."):
            try:
                if "uploaded_data" in st.session_state:
                    df = st.session_state["uploaded_data"].copy()

                    # Provide context from data
                    data_preview = df.head(5).to_string(index=False)
                    numeric_summary = df.describe().to_string()
                    system_message = (
                        "You are an expert AI assistant for industrial data analysis and sustainability. "
                        "Use the uploaded dataset to answer the user's questions based on:\n\n"
                        f"📄 Data Preview:\n{data_preview}\n\n📊 Summary Statistics:\n{numeric_summary}\n\n"
                        "If the question involves trends, inefficiencies, or recommendations, respond using the context from the data."
                    )
                else:
                    system_message = "You are an expert AI assistant for sustainability and operational analytics."

                messages = [{"role": "system", "content": system_message}]
                messages += st.session_state.chat_history

                question = user_input.lower()

                # Direct logic shortcuts
                if "least efficient" in question and "energy" in question:
                    df["Energy_Efficiency"] = df["Production_Volume"] / df["Machine_Energy"]
                    result = df.nsmallest(5, "Energy_Efficiency")[["Timestamp", "Production_Volume", "Machine_Energy", "Energy_Efficiency"]]
                    response_text = "📉 Here are the least efficient time periods based on energy efficiency:\n\n(Units: Production Volume in units, Machine Energy in kWh)"
                    st.session_state.chat_history.append({"role": "assistant", "content": response_text})
                    st.dataframe(result.style.format({"Energy_Efficiency": "{:.5f}"}))
                    return

                elif "summary of emissions" in question or "emissions by source" in question:
                    emission_cols = ['Machine_Energy', 'Water_Consumption', 'Raw_Material_Usage', 'Waste_Generated', 'Fuel_Consumption', 'Gas_Consumption']
                    factors = [0.85, 0.000298, 0.1, 0.15, 2.68, 2.03]
                    sources = ['Energy', 'Water', 'Material', 'Waste', 'Fuel', 'Gas']
                    emissions = {src: (df[col] * factor).sum() for src, col, factor in zip(sources, emission_cols, factors)}
                    emissions_df = pd.DataFrame({"Source": list(emissions.keys()), "CO2 Emissions (kg)": list(emissions.values())})
                    st.session_state.chat_history.append({"role": "assistant", "content": "📊 Emissions breakdown by source (in kilograms of CO2):"})
                    st.dataframe(emissions_df)
                    return

                elif "correlation" in question and "maintenance" in question and "carbon" in question:
                    df["CO2"] = df["Fuel_Consumption"] * 2.68 + df["Gas_Consumption"] * 2.03
                    corr = df[["Maintenance_Hours", "CO2"]].corr().iloc[0, 1]
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": f"🚰 The correlation between Maintenance Hours and CO2 emissions is {corr:.3f}.\n\n(Units: Hours vs. kg CO2)"
                    })
                    return

                elif "temperature" in question and "fuel" in question and "high" in question:
                    high_temp = df[df["Temperature"] > df["Temperature"].mean() + df["Temperature"].std()]
                    high_fuel = df[df["Fuel_Consumption"] > df["Fuel_Consumption"].mean() + df["Fuel_Consumption"].std()]
                    combined = pd.concat([high_temp, high_fuel]).drop_duplicates().sort_values("Timestamp")
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": "🌡 Days with unusually high temperature (°C) or fuel consumption (liters):"
                    })
                    st.dataframe(combined[["Timestamp", "Temperature", "Fuel_Consumption"]])
                    return

                # Fallback to OpenAI chat
                response = client.chat.completions.create(
                    model=AZURE_DEPLOYMENT,
                    messages=messages,
                    temperature=0.6,
                    max_tokens=600
                )
                reply = response.choices[0].message.content
                st.session_state.chat_history.append({"role": "assistant", "content": reply})

            except Exception as e:
                error_msg = f"⚠️ Error: {e}"
                st.session_state.chat_history.append({"role": "assistant", "content": error_msg})
