package main

func stepSessionActions(inputMask, justPressed uint32, dt float32) (uint32, bool) {
	if justPressed&1024 != 0 && (world.HP[PlayerIdx] <= 0 || world.Won) {
		InitCore()
		world.PrevInput = inputMask
	}
	if justPressed&512 != 0 && !world.Menu && world.Talk == 0 && world.HP[16] > 0 && !world.Won {
		if world.Cine == 0 {
			world.Cine = .001
		} else {
			world.Cine = 0
		}
	}
	if world.Cine > 0 {
		world.Cine += dt
		if world.Cine >= 18 {
			world.Cine = 0
		}
		justPressed = 0
	}
	if justPressed&128 != 0 && world.Talk == 0 {
		world.Menu = !world.Menu
	}
	if justPressed&64 != 0 && !world.Menu {
		if world.Talk != 0 {
			world.Talk = 0
		} else if world.Near != 0 {
			world.Talk = world.Near
			bit := uint32(1) << world.Near
			if world.Gifts&bit == 0 {
				world.Gifts |= bit
				world.Potions++
			}
		}
	}
	if justPressed&256 != 0 && world.Potions > 0 && world.HP[16] > 0 && world.HP[16] < life() {
		world.HP[16] = min(life(), world.HP[16]+45)
		world.Potions--
	}

	blocked := world.Cine > 0 || world.Menu || world.Talk != 0 || world.HP[16] <= 0 || world.Won
	return justPressed, blocked
}
