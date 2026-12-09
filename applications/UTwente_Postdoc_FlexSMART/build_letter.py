# University of Twente - Postdoc in Robotic instruments for minimally invasive surgery (FlexSMART), 2026-12-09.
import os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
APPS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("g", os.path.join(APPS, "General_Cover_Letters", "build_letters.py"))
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
g.HERE = HERE

PARAS = [
    "I am a mechatronics engineer at Aalborg University, and I feel qualified for this postdoc because my research "
    "has been about putting sensors and control into devices that work on the human body. In my Master's at CSIR-CMERI "
    "I helped fabricate silicone pneumatic muscles for a soft exosuit. I designed the outer PID loop, with integral "
    "anti-windup and error nonlinearisation, of a neural network-based gain-scheduled controller in MATLAB/Simulink and "
    "implemented it in LabVIEW to drive the muscle, with 0.3 to 0.78% tracking error (IEEE CONECCT 2022, first author).",
    "In my PhD I designed a hybrid shoulder exoskeleton where a variable stiffness spring mechanism works in parallel "
    "with a motor. I integrated the motor, encoder, FSRs, a load cell and torque sensors, built a test setup for the "
    "sensors and designed the mechanical test setups for the stiffness tests. Then I matched my model to the test data. "
    "It uses over 25% less motor energy and won the Best Paper Award at ISRM 2026 (first author). Before that I designed "
    "and modelled a novel 5-bar planar parallel robot with variable stiffness mechanisms (VSM), estimated its stiffness "
    "with less than 10% error, and quantified human arm impedance with 6 participants, using Qualisys motion capture "
    "and my own MATLAB analysis.",
    "FlexSMART caught my eye because of the pneumatic muscles. They taught me how hard a soft actuator is to model and "
    "control, which is why we needed a neural network-based controller in the first place. A soft surgical instrument "
    "has the same problem, and the surgeon needs to know what it is doing. I like that this project joins design, "
    "sensing and testing, and ends in something a person will actually use. I also hold a Senior Diploma in Fine Arts "
    "(Painting) and do graphic design in Illustrator, Photoshop and Procreate, so I make my own figures and "
    "illustrations for papers and posters.",
    "I would be excited to bring my experience with soft actuators, sensors and control, my habit of testing and "
    "improving, and new ideas to your group.",
    "My PhD research is done. My thesis writing is finished and I am only waiting for a submission date, with the "
    "defence expected in 2027. I can start as soon as my Dutch work permit allows. My CV, two references and my two "
    "first-author papers are included in this application.",
    g.END]

if __name__ == "__main__":
    import fitz
    p = g.build("AM Twente Cover Letter.pdf", dict(
        title=("Mechatronics engineer with 4 years of research experience in soft actuators, sensors and control for "
               "devices that work with the human body"),
        job="Postdoc in Robotic Instruments for Minimally Invasive Surgery", paras=PARAS,
        dear="Dear Dr. Kalpathy Venkiteswaran,"))
    d = fitz.open(p); txt = "".join(pg.get_text() for pg in d)
    assert len(d) == 1, len(d); assert "—" not in txt and "FEA" not in txt
    print(p, len(d))
