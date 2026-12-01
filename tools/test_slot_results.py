import unreal
bp=unreal.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_SlotSystemComponent')
obj=unreal.new_object(bp.generated_class())
counts=[0,0,0]
for a in range(4):
    for b in range(4):
        for c in range(4):
            expected=2 if a==b==c else (1 if a==b or a==c or b==c else 0)
            result=obj.call_method('EvaluateResult',(a,b,c))
            assert result==expected,(a,b,c,result,expected)
            counts[result]+=1
unreal.log_warning('SLOT_RESULTS_TEST_PASS 64 combinations '+str(counts))
