import streamlit as st
import random
from openai import OpenAI
import os
from dotenv import load_dotenv

# -----------------------------
# Azure OpenAI Setup
# -----------------------------

load_dotenv()

client = OpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT")
)

# -----------------------------
# UI
# -----------------------------

st.title("Office Event Planner AI")
st.header("About This Solution")

st.info("""
Office Event Planner AI uses Azure OpenAI GPT-4.1-mini to automatically create:

- Event storylines
- Team routes
- Treasure hunt clues
- Corporate engagement activities

Designed for HR teams, team-building events and office treasure hunts.
""")

participants = st.number_input(
    "Number of Participants",
    min_value=1,
    value=25
)

team_size = st.number_input(
    "Team Size",
    min_value=1,
    value=5
)

clues = st.number_input(
    "Number of Clues",
    min_value=1,
    value=4
)

theme = st.selectbox(
    "Select Theme",
    [
        "Office Mystery",
        "Spy Mission",
        "Pirate Treasure",
        "Corporate Challenge",
        "Adventure Quest"
    ]
)

route_strategy = st.selectbox(
    "Route Strategy",
    [
        "Unique Routes for Every Team",
        "Same Locations, Different Order"
    ]
)

treasure_mode = st.selectbox(
    "Treasure Mode",
    [
        "Shared Final Treasure",
        "Separate Treasure For Each Team"
    ]
)

fair_mode = st.checkbox(
    "Enable Fair Route Distribution",
    value=True
)

locations = st.text_area(
    "Enter Locations (one per line)",
    height=200
)

# -----------------------------
# Generate Event
# -----------------------------

if st.button("Generate Event"):

    locations_list = [
        location.strip()
        for location in locations.split("\n")
        if location.strip()
    ]

    if len(locations_list) < clues:
        st.error(
            "Please enter at least as many locations as clues."
        )
        st.stop()

    teams = participants // team_size

    if participants % team_size != 0:
        teams += 1

    remaining = participants % team_size

    st.success("Event Generated")

    st.write("Number of Teams:", teams)
    st.write("Remaining Participants:", remaining)
    st.write("Number of Clues:", clues)
    st.write("Theme:", theme)
    st.write("Route Strategy:", route_strategy)
    st.write("Treasure Mode:", treasure_mode)

    st.subheader("Locations")

    for location in locations_list:
        st.write("•", location)

    # -----------------------------
    # Generate Storyline Once
    # -----------------------------

    with st.spinner("Creating event storyline..."):

        storyline_prompt = f"""
        Create a short corporate treasure hunt storyline.

        Theme: {theme}

        Requirements:
        - Maximum 150 words
        - Professional tone
        - Suitable for office employees
        - Do not create clues
        - Storyline only
        """

        storyline_response = client.responses.create(
            model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
            input=storyline_prompt
        )

    st.subheader("📖 Event Storyline")
    st.markdown(storyline_response.output_text)

    # -----------------------------
    # Build Routes
    # -----------------------------

    shuffled_locations = random.sample(
        locations_list,
        len(locations_list)
    )

    for team_number in range(teams):

        team_route = []

        for i in range(clues):

            index = (
                team_number + i
            ) % len(shuffled_locations)

            team_route.append(
                shuffled_locations[index]
            )

        st.divider()

        st.subheader(
            f"Team {team_number + 1}"
        )

        st.write("### Route")

        for stop in team_route:
            st.write("➡️", stop)

        # -----------------------------
        # Generate AI Clues
        # -----------------------------

        with st.spinner(
            f"Generating clues for Team {team_number + 1}..."
        ):

            clue_prompt = f"""
            Theme: {theme}

            Locations:
            {team_route}

            Generate treasure hunt clues.

            Requirements:
            - Create one clue per location
            - Use short riddles
            - Maximum 2 sentences per clue
            - Professional office setting
            - Output in markdown format

            Format:

            ## Location Name

            Clue:
            """

            response = client.responses.create(
                model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
                input=clue_prompt
            )

        st.markdown(response.output_text)

        # -----------------------------
        # Treasure Logic
        # -----------------------------

        if treasure_mode == "Shared Final Treasure":

            st.success(
                "🏆 Shared Treasure Location"
            )

        else:

            available_treasures = [
                location
                for location in locations_list
                if location not in team_route
            ]

            if available_treasures:

                treasure = random.choice(
                    available_treasures
                )

                st.success(
                    f"🏆 Treasure Location: {treasure}"
                )

            else:

                st.success(
                    "🏆 Final Treasure"
                )