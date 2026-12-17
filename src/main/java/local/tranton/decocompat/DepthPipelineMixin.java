package local.tranton.decocompat;

import com.mojang.renderpearl.api.pipeline.ColorTargetState;
import com.mojang.renderpearl.api.pipeline.RenderPipeline;
import java.util.Arrays;
import java.util.Optional;
import net.minecraft.resources.Identifier;
import org.objectweb.asm.Opcodes;
import org.spongepowered.asm.mixin.Final;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(value = RenderPipeline.Builder.class, remap = false)
abstract class DepthPipelineMixin {
    @Unique
    private static final Identifier TRANTON_INTEGRATE_DEPTH =
            Identifier.withDefaultNamespace("pipeline/integrate_depth");

    @Shadow @Final private ColorTargetState[] colorTargetStates;
    @Shadow private int activeColorTargetStateCount;
    @Shadow private Optional<Identifier> location;

    @Inject(method = "build", at = @At(value = "FIELD", opcode = Opcodes.GETFIELD, ordinal = 0,
            target = "Lcom/mojang/renderpearl/api/pipeline/RenderPipeline$Builder;activeColorTargetStateCount:I"))
    private void tranton$preserveDepthOnlyPipeline(CallbackInfoReturnable<RenderPipeline> cir) {
        if (activeColorTargetStateCount == 5 && TRANTON_INTEGRATE_DEPTH.equals(location.orElse(null))) {
            // Decocraft 4.0.4 adds five color targets at HEAD. This pass only binds depth.
            Arrays.fill(colorTargetStates, 0, activeColorTargetStateCount, null);
            activeColorTargetStateCount = 0;
        }
    }
}
