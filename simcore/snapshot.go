package main

func buildSnapshots(out []Snapshot) int32 {
	n := world.Count
	if int(n) > len(out) {
		n = int32(len(out))
	}
	for i := int32(0); i < n; i++ {
		frame := computeAnimFrame(i)
		packedFlags := (world.Flags[i] &^ AnimFrameMask) | ((frame & 0x3) << AnimFrameShift)
		out[i] = Snapshot{
			X:     world.X[i],
			Y:     world.Y[i],
			Z:     world.Z[i],
			VX:    world.VX[i],
			VY:    world.VY[i],
			State: world.State[i],
			Flags: packedFlags | world.fight.bits(i),
			HP:    world.HP[i],
		}
	}
	if n > 25 {
		mode := uint32(0)
		if world.Menu {
			mode = 1
		}
		if world.Talk != 0 {
			mode = uint32(world.Talk) + 1
		}
		if world.HP[16] <= 0 {
			mode = 4
		}
		if world.Won {
			mode = 5
		}
		out[25] = Snapshot{float32(world.XP), float32(world.Potions), float32(world.Near), world.AnimClock, float32(world.Combo), mode, 0, life()}
		if world.Cine > 0 {
			out[25].State = 6
			out[25].VX = world.Cine
		}
	}
	return n
}

func computeAnimFrame(i int32) uint32 {
	st := world.State[i]
	if st >= 10 {
		return 0
	}
	if (world.Flags[i] & FlagIsEnemy) != 0 {
		switch st {
		case StateEnemyTelegraph:
			return 1
		case StateEnemyStrike:
			return 2
		case StateStunned:
			return 3
		default:
			return 0
		}
	}
	switch st {
	case StateAttack:
		p := 1.0 - (world.Timer[i] / moves[world.fight.move].duration)
		f := int32(p * 4.0)
		if f < 0 {
			f = 0
		} else if f > 3 {
			f = 3
		}
		return uint32(f)
	case StateParry:
		p := 1.0 - (world.Timer[i] / ParryWindow)
		f := int32(p * 4.0)
		if f < 0 {
			f = 0
		} else if f > 3 {
			f = 3
		}
		return uint32(f)
	case StateAscend:
		return uint32(world.AnimClock*16.0) & 3
	case StateRun:
		return uint32(world.AnimClock*12.0) & 3
	case StateJump:
		if world.VY[i] < -340 {
			return 0
		}
		return 1
	case StateFall:
		if world.VY[i] < 260 {
			return 2
		}
		return 3
	default:
		return uint32(world.AnimClock*4.0) & 3
	}
}
