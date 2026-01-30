from pyscript import document

def Give_team(e):

    output = document.getElementById("output")

    reg_radio = document.querySelector('input[name="registration"]:checked')
    clr_radio = document.querySelector('input[name="clearance"]:checked')
    section = document.getElementById("Sections").value

    if not reg_radio or not clr_radio or section == "no":
        output.innerHTML = "<p>Please get registered for intrams and get clearance from the clinic.</p>"
        return #if the user didnt answer yes to any of the radios, this is will display because both radios need to be checked

    registration = reg_radio.value #gets the value from radio selected
    clearance = clr_radio.value #also gets the value from radio selected

    teams = {
        "E": ("Red Bulldogs", "BULLDOGS.png"),
        "R": ("Green Hornets", "HORNETS.png"),
        "S": ("Yellow Tigers", "TIGERS.png"),
        "T": ("Blue Bears", "BEARS.png"),
        "J": ("Yellow Tigers", "TIGERS.png")
    }#dictionary connects each team to their image

    team, img = teams[section] # Get the team name and image based on the user's section

    output.innerHTML = f"""
    <h3>Congratulations!</h3>
    <p>Welcome to the <strong>{team}</strong>!</p>
    <img src="{img}" width="220" class="rounded">
    """  # displays the result/output
