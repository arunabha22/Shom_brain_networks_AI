# General cover letters (his order 2026-11-29): one for Mechanical / Mechanical Design / R&D Engineer roles and one
# for Mechatronics Engineer roles. No company name, "Dear Hiring Team", NEW DOCUMENT FORMAT letter layout.
import os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
APPS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("t", os.path.join(APPS, "Sample_New_Format", "build_sample.py"))
t = importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
from reportlab.platypus import SimpleDocTemplate, Spacer, HRFlowable
from reportlab.lib.units import cm
from reportlab.lib.pagesizes import A4
P, NAME, ACC, ACC2, BLACK, W, H = t.P, t.NAME, t.ACC, t.ACC2, t.BLACK, t.W, t.H

CLOSE_PHD = ("I am in the final stage of my PhD. My research is done, and I am available to move into an industrial "
             "engineering role while I finish my thesis. I am open to relocating.")
END = "Thank you for your time. I look forward to hearing from you."

LETTERS = {
    "AM General Mechanical Design RD Cover Letter.pdf": dict(
        title=("Mechanical engineer with 4 years of research experience designing mechanisms and taking them from sketch to "
               "tested prototype"),
        job="Mechanical Design / R&amp;D Engineer",
        paras=[
            "I am a mechanical engineer finishing my PhD at Aalborg University, and I feel qualified for this role "
            "because I have spent the last few years taking designs from a sketch to a part that works on a real "
            "person. I designed a hybrid shoulder exoskeleton in SolidWorks, where a spring mechanism pretensioned by "
            "a worm gear works in parallel with a motor. I optimised it with a genetic algorithm, made the 3D models, "
            "drawings and BOM, 3D printed the first parts, and worked with an external manufacturer who CNC machined "
            "the final aluminium parts. Then I tested its stiffness on a physical test setup and matched my model to "
            "the data. It uses over 25% less motor energy and won the Best Paper Award at ISRM 2026.",
            "Before that, I designed and modelled a novel 5-bar planar parallel robot with variable stiffness "
            "mechanisms, estimated its stiffness with less than 10% error, and used it to quantify human arm "
            "impedance with 6 participants.",
            "What I like most in R&amp;D is the loop. You sketch, model, build, test, and then fix what the test shows "
            "you. I still have ideas I want to explore, like origami-based and Bowden cable exoskeletons. Drawing helps "
            "me a lot here. I hold a Senior Diploma in Fine Arts (Painting) and do graphic design in Illustrator, "
            "Photoshop and Procreate, so most of my ideas start as hand sketches and I can make clear visuals for a "
            "team.",
            "I would be excited to bring my mechanism design experience, my habit of testing and improving, and new "
            "ideas to your team.",
            CLOSE_PHD, END]),
    "AM General Mechatronics Cover Letter.pdf": dict(
        title=("Mechatronics engineer with 4 years of research experience building pneumatic and motor-driven systems that "
               "move with the human body"),
        job="Mechatronics Engineer",
        paras=[
            "I am a mechatronics engineer finishing my PhD at Aalborg University, and I feel qualified for this role "
            "because my work has always sat where mechanics, actuators, sensors and control meet. On my hybrid "
            "shoulder exoskeleton, a spring mechanism works in parallel with a motor. I designed it in SolidWorks, "
            "integrated the motor, encoder, FSRs, a load cell and torque sensors, and built a test setup for the "
            "sensors. I also implemented an Arduino-based trigger to sync the device with Qualisys recordings during "
            "tests with people. It uses over 25% less motor energy and won the Best Paper Award at ISRM 2026.",
            "In my Master's at CSIR-CMERI I worked in a team of 4 on a soft exosuit driven by silicone pneumatic "
            "muscles, and I helped fabricate the muscles. I designed the outer PID loop, with integral anti-windup and error nonlinearisation, of a neural "
            "network-based gain-scheduled controller in MATLAB/Simulink and implemented it in LabVIEW to drive the "
            "muscle, with 0.3 to 0.78% tracking error (IEEE CONECCT 2022).",
            "What keeps me in mechatronics is seeing a system move for the first time and then making it better after "
            "each test. It started in my Bachelor's, with an arm exoskeleton and exo glove driven by servo motors and "
            "Arduino control, which won the Best Major Project Award. I also hold a Senior Diploma in Fine Arts "
            "(Painting) and do graphic design in Illustrator, Photoshop and Procreate, which helps me sketch ideas and "
            "explain them clearly to a team.",
            "I would be excited to bring my hands-on mechatronics experience, my habit of testing and improving, and "
            "new ideas to your team.",
            CLOSE_PHD, END]),
}

def build(fname, d):
    path = HERE + fname
    head = [P(NAME, size=22, bold=True, color=ACC, after=3, lead=1.1),
            P(d["title"], size=11.5, bold=True, color=ACC2, after=4, lead=1.25),
            HRFlowable(width="100%", thickness=1.1, color=ACC2, spaceBefore=2, spaceAfter=12),
            P("<b>Application for %s</b>" % d["job"], size=11.5, color=BLACK, after=8),
            P(d.get("dear", "Dear Hiring Team,"), size=10.5, color=BLACK, after=7)]
    body = [P(x, size=10.2, color=BLACK, after=7, lead=1.34) for x in d["paras"]] + [
        Spacer(0, 4), P("Best regards,", size=10.2, color=BLACK, after=2),
        P("<b>%s</b>" % NAME, size=10.5, color=BLACK, after=2),
        P("+45 71 62 24 00 &nbsp;|&nbsp; somrkmv1997@gmail.com &nbsp;|&nbsp; 97arunabhasit027@gmail.com &nbsp;|&nbsp; "
          "<link href='https://arunabha22.github.io/arunabha-majumder/' color='#2E75B6'>"
          "<u>arunabha22.github.io/arunabha-majumder</u></link>", size=8.6, after=0)]
    def deco(c, doc):
        c.saveState(); c.setFillColor(ACC); c.rect(0, H - 0.35 * cm, W, 0.35 * cm, stroke=0, fill=1)
        c.rect(0, 0, W, 0.2 * cm, stroke=0, fill=1); c.restoreState()
    SimpleDocTemplate(path, pagesize=A4, leftMargin=2.1 * cm, rightMargin=2.1 * cm, topMargin=1.7 * cm,
                      bottomMargin=1.4 * cm, title="Arunabha Majumder Cover Letter", author=NAME, creator=NAME,
                      producer=NAME, subject="", keywords="").build(head + body, onFirstPage=deco)
    t.shrink(path); return path

if __name__ == "__main__":
    for f, d in LETTERS.items(): print(build(f, d))
