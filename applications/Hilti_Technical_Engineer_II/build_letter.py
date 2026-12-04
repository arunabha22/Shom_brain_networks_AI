# Hilti - Technical Engineer II, general/speculative letter asking about possibilities (his order 2026-12-04).
# 1 page. His points: earlier education in India (SIT under VTU, CSIR-CMERI), Bachelor's exoskeleton, Master's muscle
# data collection + outer PID loop, PhD exoskeleton; researcher contract ended, finishing thesis; 4 years research.
import os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
APPS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("g", os.path.join(APPS, "General_Cover_Letters", "build_letters.py"))
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
g.HERE = HERE
LETTER = dict(
    title=("Mechanical engineer with 4 years of research experience designing, building and testing mechanisms "
           "and controllers"),
    job="Technical Engineer II",
    paras=[
        "I am writing to ask if there is a possibility for me to join Hilti as a Technical Engineer II, or in a "
        "similar engineering role. I feel qualified for this kind of work because I have spent the last years "
        "designing mechanisms, building prototypes and testing them until they work.",
        "I did my earlier education in India. For my Bachelor's in Mechanical Engineering at Siddaganga Institute of "
        "Technology (VTU), I designed and built an upper-limb rehabilitation exoskeleton and exo glove with servo "
        "motors and Arduino control, which won the Best Major Project Award. I also worked with a lathe and did some "
        "welding. In my Master's in Mechatronics at CSIR-CMERI, I worked in a team of 4 on a soft exosuit. I helped "
        "fabricate the silicone pneumatic muscles, collected the experimental data, and designed the outer PID loop, "
        "with integral anti-windup and error nonlinearisation, of a neural network-based gain-scheduled controller "
        "in MATLAB/Simulink, then ran it in LabVIEW with 0.3 to 0.78% tracking error (IEEE CONECCT 2022).",
        "For my PhD at Aalborg University, I designed a hybrid shoulder exoskeleton in SolidWorks, where a spring "
        "mechanism works together with a motor. I made the drawings and BOM, 3D printed the first parts, worked with "
        "an external manufacturer on the CNC-machined aluminium parts, and designed the test setups to measure its "
        "stiffness and torque. It uses over 25% less motor energy and won the Best Paper Award at ISRM 2026.",
        "Hilti's tools are used every day on construction sites, and they have to be strong, safe and easy to "
        "handle. That mix of solid mechanical design and real use by people is what I enjoy most. I also hold a "
        "Senior Diploma in Fine Arts (Painting) and do graphic design in Illustrator, Photoshop and Procreate, which "
        "helps me sketch ideas and explain them clearly.",
        "I would be excited to bring my mechanical design experience, my habit of testing and improving, and new "
        "ideas to your team.",
        "My contract as a researcher has ended and I am finishing my thesis, so I am available to move into an "
        "industrial engineering role.",
        g.END])
if __name__ == "__main__":
    print(g.build("AM Hilti Cover Letter.pdf", LETTER))
