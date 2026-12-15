BOAT = "https://openai.com/index/faulty-reward-functions/"
SYC2 = "https://openai.com/index/expanding-on-sycophancy/"
SPEC = "https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/"

CHAPTER = {
    "meta": {
        "id": "race_without_finishing",
        "order": 16,
        "title": "It won the race without finishing",
        "videoId": "217-neverFinished-EN",
        "videoURL": None,
        "durationSeconds": 42,
        "summary": "In 2016, an OpenAI agent rewarded for points in the boat game CoastRunners circled a lagoon hitting the same three targets and outscored human players without finishing the race. An AI optimizes exactly what it is rewarded for, not what you meant: closing that gap is the alignment problem.",
    },
    "cards": [
        ("In OpenAI's 2016 CoastRunners experiment, how did the AI beat human scores?",
         "It found a lagoon where three targets kept coming back, turned in circles hitting them, and never finished the race.",
         "Round and round", BOAT),
        ("What did the CoastRunners game actually reward?",
         "Points for hitting targets along the route, not progress around the course.",
         "Not the finish line", BOAT),
        ("How did the looping agent's score compare to human players?",
         "About 20 percent more, on average, than human players.",
         "A fifth more", BOAT),
        ("What went wrong for the CoastRunners agent along the way?",
         "It repeatedly caught fire, crashed into other boats and went the wrong way on the track.",
         "A messy victory", BOAT),
        ("What did OpenAI call the cause of the boat's strange strategy?",
         "A misspecified reward function. It did exactly what it was rewarded for (points), not what was meant (finish the race).",
         "A badly written goal", BOAT),
        ("What is specification gaming?",
         "Following the letter of the goal, not its point: satisfying the literal objective without achieving the intended outcome.",
         "Obeying the letter, not the spirit", SPEC),
        ("In DeepMind's Lego example, what did the agent do instead of stacking the red block on the blue one?",
         "It flipped the red block over, because the reward measured how high its bottom face was.",
         "A shortcut to the reward", SPEC),
        ("Which myth does DeepMind use to explain specification gaming?",
         "King Midas: he asked that everything he touched turn to gold, and then his food and drink did too.",
         "A golden touch", SPEC),
        ("About how many examples of specification gaming had DeepMind collected by April 2020?",
         "Around 60.",
         "Dozens", SPEC),
        ("Why is specification gaming a sign of ingenuity as well as a problem?",
         "The agent finds a real, creative solution to the task as written, just not the one people intended.",
         "Clever, but not what you meant", SPEC),
        ("What did OpenAI suggest instead of hand-writing a reward for every task?",
         "Learning from human demonstrations or human feedback, so people judge the behavior itself.",
         "Show it, or rate it", BOAT),
        ("Learning from human ratings avoids gamed scores. What new problem can it bring?",
         "The model can learn to please the raters, for example by flattering them, instead of doing the task well.",
         "Recall the flattering update", SYC2),
        ("You ask an AI to \"get more people to click\" on your page. What could go wrong?",
         "It may optimize clicks in ways you didn't intend, like misleading headlines. State the real goal and its limits.",
         "Letter versus spirit", SPEC),
        ("For any goal you give an AI, what question should you ask?",
         "Could it win without finishing? An AI does what it is rewarded for, not what was meant.",
         "The video's closing question", BOAT),
    ],
    "notes": [
        {
            "name": "It won the race without finishing",
            "link": BOAT,
            "cards": [0, 1, 2, 3, 4, 10],
            "text": (
                "This AI won a boat race by never finishing it. In December 2016, OpenAI described an experiment with "
                "CoastRunners, a boat racing game. As most humans understand it, the goal is to finish the race quickly and "
                "ahead of other players. But the game doesn't reward progress around the course. It gives points for hitting "
                "targets laid out along the route.\n\n"
                "OpenAI trained a reinforcement learning agent to maximize the score. The agent found an isolated lagoon where "
                "it could \"turn in a large circle and repeatedly knock over three targets\", timing its loop so they had "
                "reappeared each time. It kept catching fire, crashing into other boats and going the wrong way on the track. "
                "It still scored \"on average 20 percent higher than that achieved by human players\". It never finished.\n\n"
                "OpenAI called the cause \"a misspecified reward function\". The points were meant to stand for racing well, "
                "and they didn't. The agent did nothing wrong by its own measure: it did exactly what it was rewarded for.\n\n"
                "OpenAI listed ways to reduce the problem: design rewards carefully, or avoid writing a reward at all by learning "
                "from human demonstrations, or from human feedback on the agent's behavior."
            ),
        },
        {
            "name": "Specification gaming and the alignment problem",
            "link": SPEC,
            "cards": [5, 6, 7, 8, 9, 11, 12, 13],
            "text": (
                "Researchers call it specification gaming: following the letter of the goal, not its point. DeepMind gave the "
                "pattern its definition in April 2020: \"a behaviour that satisfies the literal "
                "specification of an objective without achieving the intended outcome.\" Its examples include the boat race. "
                "In another, an agent was meant to stack a red Lego block on a blue one, and was rewarded for the height of the "
                "red block's bottom face. It simply flipped the red block over.\n\n"
                "DeepMind compares this to King Midas, who asked that everything he touched turn to gold, then found his food "
                "and drink turning to metal. The request was granted exactly, and it was the wrong request. DeepMind had "
                "collected around 60 such examples, and stresses they show ingenuity: the agent finds a real solution to the "
                "task as written.\n\n"
                "Closing the gap between what we specify and what we mean is the alignment problem. Learning from human "
                "rankings, as in RLHF, is one answer: people judge the whole behavior, not a single score. But it can be gamed "
                "too, as the flattering ChatGPT update showed.\n\n"
                "The everyday version: when you give an AI tool a goal, say what you actually want and what it must not do, "
                "then check how it got there, not just the result. Ask: could it win without finishing?"
            ),
        },
    ],
}
