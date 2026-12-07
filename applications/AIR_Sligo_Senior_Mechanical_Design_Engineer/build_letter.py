# AIR Sligo (Ireland) - Senior Mechanical Design Engineer (automation). Scored ~40 (4+ yrs, commissioning, FMEA,
# EU machine docs). His order 2026-12-07: draft a cover letter (safe defaults; questions not answered). Not claimed:
# FMEA, risk assessments, pneumatic schematics, CE/Machinery Directive docs, commissioning, project management.
import os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
APPS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("g", os.path.join(APPS, "General_Cover_Letters", "build_letters.py"))
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
g.HERE = HERE
LETTER = dict(
    title="Mechatronics engineer with 4 years of research experience designing, building and debugging mechanisms",
    job="Senior Mechanical Design Engineer",
    paras=[
        "I am a mechatronics engineer, and I feel qualified for this role because designing mechanisms in SolidWorks "
        "and then building and debugging them until they meet the spec is what I have done for the last years. For "
        "my PhD at Aalborg University I designed a hybrid shoulder exoskeleton, where a spring mechanism pretensioned "
        "by a worm gear works in parallel with a motor. I made the drawings and BOM, worked with an external "
        "manufacturer and suppliers on the CNC-machined aluminium parts, integrated the motor, encoder and sensors, "
        "and designed the test setups. It uses over 25% less motor energy and won the Best Paper Award at ISRM 2026.",
        "I also know pneumatics and servo systems from the hands-on side. In my Master's I worked in a team of 4 on a "
        "soft exosuit driven by silicone pneumatic muscles and pressure valves, and designed the outer PID loop, with "
        "integral anti-windup and error nonlinearisation, of its controller. In my Bachelor's I built an arm "
        "exoskeleton with servo motors and Arduino control. Later I guided an MTech research assistant on how to "
        "implement a controller, so I am used to explaining a design and helping someone make it work.",
        "What draws me to AIR is the mix of custom design work and real time on the build floor, where you see your "
        "design work or fail and then fix it. I also hold a Senior Diploma in Fine Arts (Painting) and do graphic "
        "design in Illustrator, Photoshop and Procreate, which helps me make clear drawings and explain ideas to "
        "customers and technicians.",
        "I would be excited to bring my mechanism design experience, my habit of testing and debugging, and new "
        "ideas to your design team.",
        "My thesis writing is finished and I am only waiting for a submission date, so I can start soon. I am happy "
        "to relocate to Sligo.",
        g.END])
if __name__ == "__main__":
    print(g.build("AM AIR Cover Letter.pdf", LETTER))
