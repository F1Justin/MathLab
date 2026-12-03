import RoundedBoxes
import Mathlib.Tactic.IntervalCases

namespace MathLab.PhaseNine.Gamma
open MathLab.PhaseNine

def parameter (i : ℕ) : Box := ⟨i, i+1⟩

def horner (i : ℕ) : List Box → Box
  | [] => .point 0
  | a :: as => a.add (((horner i as).mul (parameter i)).roundDiv 256)

def eval (s : ℝ) : List ℝ → ℝ
  | [] => 0
  | a :: as => a + eval s as * s

theorem horner_sound {i : ℕ} {s : ℝ} (hi : (parameter i).Contains (256*s))
    {bs : List Box} {vs : List ℝ} (h : List.Forall₂ Box.Contains bs vs) :
    (horner i bs).Contains (eval s vs) := by
  induction h with
  | nil => simpa [horner, eval] using Box.point_sound 0
  | cons hab _ ih =>
    have hm := Box.roundDiv_sound (Box.mul_sound ih hi) (show (0:ℤ)<256 by decide)
    have ha := Box.add_sound hab hm
    simpa only [horner, eval, Int.cast_ofNat, mul_div_assoc, mul_comm 256 s,
      mul_div_cancel_right₀ s (show (256:ℝ) ≠ 0 by norm_num)] using ha

def widened (i : ℕ) (bs : List Box) (r : ℤ) : Box :=
  (horner i bs).add ⟨-r,r⟩

def Models (bs : List Box) (r : ℤ) (s x : ℝ) : Prop :=
  ∃ vs : List ℝ, List.Forall₂ Box.Contains bs vs ∧ |x-eval s vs| ≤ r

theorem model_sound {i : ℕ} {s x : ℝ} {bs : List Box} {r : ℤ}
    (hs : (parameter i).Contains (256*s)) (hm : Models bs r s x) :
    (widened i bs r).Contains x := by
  obtain ⟨vs, hv, he⟩ := hm
  have herr : (Box.mk (-r) r).Contains (x-eval s vs) := by
    simpa [Box.Contains] using abs_le.mp he
  simpa [widened] using Box.add_sound (horner_sound hs hv) herr

private theorem cover (n : ℕ) {y : ℝ} (h0 : 0 ≤ y) (hn : y ≤ (n:ℝ)+1) :
    ∃ i : ℕ, i ≤ n ∧ (parameter i).Contains y := by
  induction n with
  | zero => exact ⟨0, Nat.le_refl 0, by simpa [parameter,Box.Contains] using And.intro h0 hn⟩
  | succ n ih =>
    by_cases h : y ≤ (n:ℝ)+1
    · obtain ⟨i,hi,hy⟩ := ih h
      exact ⟨i, Nat.le_trans hi (Nat.le_succ n), hy⟩
    · refine ⟨n+1, Nat.le_refl _, ?_⟩
      simpa [parameter,Box.Contains] using And.intro (le_of_not_ge h) hn

def pData : List Box := [
  ⟨-74815893423771423104512075142992523866,-74815893423769081843753566698460537848⟩,
  ⟨-220580351793789079305678702039838719992,-220580351793786738044920285527770240146⟩,
  ⟨-189760819881838900353887629046162981795,-189760819881836559093129229349844635953⟩,
  ⟨-17769447468588211393701775386495316955,-17769447468585870132943377134973822685⟩,
  ⟨-531554995671518809568445969296896702,-531554995669177548810047799480081064⟩,
  ⟨5103219220537266664562444028279049,5103219222878527422960610392754045⟩,
  ⟨734521196565448057447378898425081,734521198906708815845545146311647⟩,
  ⟨17788274924480985700944210079557,17788277265741744099110454684543⟩,
  ⟨45828350352927271837511274172,45830691613685670003755799934⟩,
  ⟨-6501332042318014539094008208,-6498990781559616372849484122⟩,
  ⟨-142097386417066546880563181,-139756125658668380636039129⟩,
  ⟨-1782423738374740611004067,558837020023425633519983⟩,
  ⟨-1146114316746545565533848,1195146441651620678990202⟩,
  ⟨-1170123531494984574051331,1171137226903181670472717⟩,
  ⟨-1170627426662011786226589,1170633331736154458297459⟩,
  ⟨-1170630417074199528433703,1170630341323966716090345⟩,
  ⟨-1170630380068229717225681,1170630378329936527298365⟩]
def pTail : ℤ := 673342487655097429162078568366167

def dData : List Box := [
  ⟨900155251488712505288234772869981040071415,900155251488750864504491592549913891381465⟩,
  ⟨-10077745797452175528465205743040683267156420,-10077745797452137169248949295513872866298208⟩,
  ⟨-802455295118353990581932205933319236736118,-802455295118315631365675826919911973800190⟩,
  ⟨7408132676254769178581873217991477985870,7408132676293128394838246315326983577532⟩,
  ⟨2646279308164925521723679990653293329508,2646279308203284737980052752056027331982⟩,
  ⟨94879952396527630476938325677095619840,94879952434886846733311072836806752118⟩,
  ⟨303679165229029768762187633991707017,303679203588246025134934311319230385⟩,
  ⟨-65227638373959778588252324634269353,-65227600014743522215505660917439191⟩,
  ⟨-1843108446127526511481640283026678,-1843070086911270138734976895473720⟩,
  ⟨-12650886362618500476120289431820,-12612527146362127729456908859036⟩,
  ⟨375255614526023438763898836830,413614830782396185427279273364⟩,
  ⟨-8404229215232892208633296486,29954987041139854454747133796⟩,
  ⟨-19096016334614838297183626092,19263199921757908366196800760⟩,
  ⟨-19180533885408672517131596411,19178682370964074146248827537⟩,
  ⟨-19179636071526829157560022378,19179580184845917505820399060⟩,
  ⟨-19179608360009471960876448036,19179607896363274702503971212⟩,
  ⟨-19179608127358866479251981726,19179608129013880184128435592⟩]
def dTail : ℤ := 5516021658870558098195640015789935243

def hData : List Box := [
  ⟨-283798751475600473423728122929351356512495250661,-283798751475599844946328976685009063036524880001⟩,
  ⟨-1247679110049517979052532683386784018737381966,-1247679110048889501653387972472125265811182042⟩,
  ⟨4148131158990072920255307367064463141590840791,4148131158990701397654451794878366746604736633⟩,
  ⟨276377481909237487321856488886221819896574589,276377481909865964721000892199852834725521387⟩,
  ⟨2709114492085942596309394877305890861184023,2709114492714419995453796797089848744173621⟩,
  ⟨-331321300045597163915756881819122553405488,-331321299417119764771355021229552154104930⟩,
  ⟨-13830641039747669981540823792737435575689,-13830640411270270837138965210874654387477⟩,
  ⟨-140344234682975495190086642359536153317,-140343606205576350788228117218446270285⟩,
  ⟨4443527611421048562774962576710526312,4444156088820192964633486343961684230⟩,
  ⟨161808898822866239785559428055432754,162437376222010641644083166154798498⟩,
  ⟨1364478804688148635458144912779442,1992956203832550493981882444606216⟩,
  ⟨-330715533955773851496116951772085,297761865188628007027620555630417⟩,
  ⟨-314920019260654843597828306425976,313557379883747014925909188102836⟩,
  ⟨-314245819910081745506654922575385,314231579234320113017082561053511⟩,
  ⟨-314238681737413253863064298659790,314238717406988604660673175561610⟩,
  ⟨-314238698249595877683874183301513,314238700894805980839863282702581⟩,
  ⟨-314238699558019807122697506395665,314238699586382051401039952367449⟩]
def hTail : ℤ := 45187249429467611940377182901734883806564

def pass (i : ℕ) : Bool :=
  fails (widened i pData pTail) (widened i dData dTail) (widened i hData hTail)

private def block (b : ℕ) : Bool := (List.range 16).all (fun j => pass (16*b+j))

private theorem checked0 : block 0 = true := by decide +kernel
private theorem checked1 : block 1 = true := by decide +kernel
private theorem checked2 : block 2 = true := by decide +kernel
private theorem checked3 : block 3 = true := by decide +kernel
private theorem checked4 : block 4 = true := by decide +kernel
private theorem checked5 : block 5 = true := by decide +kernel
private theorem checked6 : block 6 = true := by decide +kernel
private theorem checked7 : block 7 = true := by decide +kernel
private theorem checked8 : block 8 = true := by decide +kernel
private theorem checked9 : block 9 = true := by decide +kernel
private theorem checked10 : block 10 = true := by decide +kernel
private theorem checked11 : block 11 = true := by decide +kernel
private theorem checked12 : block 12 = true := by decide +kernel
private theorem checked13 : block 13 = true := by decide +kernel
private theorem checked14 : block 14 = true := by decide +kernel
private theorem checked15 : block 15 = true := by decide +kernel

/-- The kernel checks the 256 cells in bounded batches. -/
theorem kernel_tiles :
    (block 0 && block 1 && block 2 && block 3 && block 4 && block 5 && block 6 && block 7 && block 8 && block 9 && block 10 && block 11 && block 12 && block 13 && block 14 && block 15) = true := by
  rw [checked0, checked1, checked2, checked3, checked4, checked5, checked6, checked7, checked8, checked9, checked10, checked11, checked12, checked13, checked14, checked15]
  rfl

private theorem checkedBlock (b : ℕ) (hb : b < 16) : block b = true := by
  interval_cases b
  · exact checked0
  · exact checked1
  · exact checked2
  · exact checked3
  · exact checked4
  · exact checked5
  · exact checked6
  · exact checked7
  · exact checked8
  · exact checked9
  · exact checked10
  · exact checked11
  · exact checked12
  · exact checked13
  · exact checked14
  · exact checked15

theorem boxes_pass : (List.range 256).all pass = true := by
  apply List.all_eq_true.mpr
  intro i hi
  have h : i < 256 := List.mem_range.mp hi
  have good := checkedBlock (i / 16) (by omega)
  have chosen := List.all_eq_true.mp good (i % 16) (List.mem_range.mpr (Nat.mod_lt _ (by decide)))
  change pass (16 * (i / 16) + i % 16) = true at chosen
  simpa only [Nat.div_add_mod] using chosen

theorem model_laguerre {s p d h : ℝ} (hs0 : 0 ≤ s) (hs1 : s ≤ 1)
    (hp : Models pData pTail s p) (hd : Models dData dTail s d)
    (hh : Models hData hTail s h) : d^2 < p*h := by
  obtain ⟨i,hi,hs⟩ := cover 255 (y:=256*s) (by linarith) (by norm_num; linarith)
  have hc := (List.all_eq_true.mp boxes_pass) i (List.mem_range.mpr (by omega : i<256))
  exact fails_sound (model_sound hs hp) (model_sound hs hd) (model_sound hs hh) hc

#print axioms horner_sound
#print axioms kernel_tiles
#print axioms boxes_pass
#print axioms model_laguerre
end MathLab.PhaseNine.Gamma
