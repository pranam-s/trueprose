# 47 services on the new orchestration layer

The migration is done! All 47 services are on the new orchestration layer now, and scheduling is ~35% faster than it was on the old layer. Which is more than I was expecting! I have a guess about why it's faster, but it's honestly just a guess, so I'll keep it to myself until it survives load testing.

One thing that isn't done: the backlog processor is still on Redis 5, and it needs an upgrade. I don't have a date for that one yet, and it's the part of this update I'm least happy about.

Load testing is next week (the part I'm most nervous about). The idea is to hit the new layer with realistic traffic and see if the 35% is still there under a real workload. After that comes cutover planning, which is where we figure out how the old layer actually goes away. I know the least about that part right now. I have a bunch of questions and not much of a plan yet (that's what the planning step is for, I figure?).

I'll write another update after load testing. Ideally it just says the 35% held up.

No source for: the orchestration layer's name, migration dates, the team's size, and the reason scheduling got faster (left explicitly as an unstated guess rather than invented).
