import os 
import streamlit as st 
from crewai import Agent, Task, Crew, Process, LLM

st.header("🎮Conhecimento sobre jogos🎮.")
st.write("Informe o tema e gere um material informativo sobre jogos.")

genero = st.text_input("Genero:", placeholder="Ex: Ação, Aventura, RPG.")
plataforma = st.text_input("Plataforma:", placeholder="Ex: console , smartphone.")
caracteristicas = st.text_input("caracteristicas do jogo: ", placeholder="Ex: single player, mundo aberto, RPG.")

executar = st.button("Gerar Informações")
api_key = ''

if executar:
    llm = LLM(
        model="groq/llama-3.3-70b-versatile",
        api_key=api_key,
        temperature=0.3
    )

    agente_genero= Agent(
        role="Pesquisador de jogos.",
        goal=(
            "Escrever sobre o genero do {genero} alinhado com a {plataforma}. "
            "Pesquisar jogos que tenham elementos do {genero}."
            "Criar uma lista de jogos populares do {genero}."
        ),
        backstory="Você dá indicações de jogos baseados no {genero} do jogo.",
        llm=llm,
        verbose=False
    )

    agente_plataforma = Agent(
        role="Pesquisador de hardware.",
        goal=(
            "Pesquisar os jogos disponíveis para a plataforma {plataforma}."
        ),
        backstory="Você pesquisa jogos disponíveis para diferentes plataformas.",
        llm=llm,
        verbose=False
    )

    agente_caracteristica = Agent(
        role=" Analista de jogos.",
        goal=(
            "Criar uma lista de jogos que tenham as {caracteristicas}. "
            "Você identifica as {caracteristicas} e relaciona com jogos populares que as possuam."
        ),
        backstory="Você informa jogos baseado em características.",
        llm=llm,
        verbose=False
    )
    agente_resumo = Agent(
        role=" Resumista de informações de jogos.",
        goal=(
            "Você lê as outras listas, resume as informações e cria um resumo didático sobre o jogo {genero} para a plataforma {plataforma} com as características {caracteristicas}."
            "Você condensa as informações em outra lista" 
        ),
        backstory="Você resume informações de jogos de forma didática.",
        llm=llm,
        verbose=False
    )


    t_genero = Task(
        description=(
            "Criar uma lista com nomes de 10 jogos populares do gênero {genero}."
            "Com marcadores. Formate em Markdown com Título."
        ),
        agent=agente_genero,
        expected_output=(
            "Uma lista com marcadores em Markdown com Título."
        )
    )

    t_plataforma = Task(
        description=(
            "Crie uma lista com nomes de 10 jogos populares disponíveis na plataforma {plataforma}."
        ),
        agent=agente_plataforma,
        expected_output="Lista numerada (10) em Markdown."
    )

    t_caracteristicas = Task(
        description=(
            "Criar uma lista com nomes de 10 jogos que possuam as seguintes características: {caracteristicas}. "
        ),
        agent=agente_caracteristica,
        expected_output="Lista numerada (10) em Markdown com descrições."
    )
    t_resumo = Task(
        description=(
            "Criar uma lista que resuma as informações das outras listas sobre o jogo {genero} para a plataforma {plataforma} com as características {caracteristicas}."
        ),
        agent=agente_resumo,
        expected_output="Lista numerada (10) em Markdown com descrições.",
        context=[t_genero, t_plataforma, t_caracteristicas]
    )



    agents = [agente_genero, agente_plataforma, agente_caracteristica, agente_resumo]
    tasks = [t_genero, t_plataforma, t_caracteristicas, t_resumo]

    crew = Crew(
        agents=agents,
        tasks=tasks,
        process=Process.sequential
    )

    crew.kickoff(inputs={
        "genero": genero,
        "plataforma": plataforma,
        "caracteristicas": caracteristicas
    })

    genero_out = getattr(t_genero, "output", None) or getattr(t_genero, "result", "") or ""
    plataforma_out = getattr(t_plataforma, "output", None) or getattr(t_plataforma, "result", "") or ""
    caracteristicas_out = getattr(t_caracteristicas, "output", None) or getattr(t_caracteristicas, "result", "") or ""
    resumo_out = getattr(t_resumo, "output", None) or getattr(t_resumo, "result", "") or ""
    

    aba_genero, aba_plataforma, aba_caracteristicas, aba_resumo= st.tabs(
        ["Gênero", "Plataforma", "Características", "Resumo"]
    )

    with aba_genero:
        st.markdown(genero_out)
    with aba_plataforma:
        st.markdown(plataforma_out)
    with aba_caracteristicas:
        st.markdown(caracteristicas_out)
    with aba_resumo:
        st.markdown(resumo_out)
