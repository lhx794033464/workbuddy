'use client';

import { Loader2 } from 'lucide-react';
import { cn } from '@/lib/utils';

interface LoadingSpinnerProps {
  /** 尺寸: sm=24px | md=32px(default) | lg=48px */
  size?: 'sm' | 'md' | 'lg';
  /** 是否显示文字提示 */
  label?: string;
  /** 是否使用骨架屏模式(铺满容器) */
  skeleton?: boolean;
  /** 骨架屏行数(skeleton=true时) */
  lines?: number;
  /** 自定义类名 */
  className?: string;
}

/**
 * 统一加载指示器组件
 *
 * 替代原先分散在各页面的 3-4 种不同 loading 实现:
 * - animate-spin + border-b-2 (customers/[id], customers/new)
 * - Loader2 icon (customers 同步弹窗)
 * - 手写 "思考中..." + bounce dots (home/chat)
 * - 纯文字 "正在加载..." (login)
 */
export function LoadingSpinner({
  size = 'md',
  label,
  skeleton = false,
  lines = 4,
  className,
}: LoadingSpinnerProps) {
  const sizeMap = { sm: 'w-5 h-5', md: 'w-8 h-8', lg: 'w-12 h-12' };
  const textSize = { sm: 'text-xs', md: 'text-sm', lg: 'text-base' };

  if (skeleton) {
    return (
      <div className={cn('space-y-3 p-4', className)}>
        {Array.from({ length: lines }).map((_, i) => (
          <div
            key={i}
            className={cn(
              'skeleton rounded-md',
              i === lines - 1 ? 'w-2/3' : 'w-full',
              i % 2 === 0 ? 'h-5' : 'h-4'
            )}
          />
        ))}
      </div>
    );
  }

  return (
    <div className={cn('flex flex-col items-center justify-center gap-3', className)}>
      <Loader2 className={cn(sizeMap[size], 'animate-spin text-primary')} />
      {label && (
        <p className={cn(textSize[size], 'text-muted-foreground')}>{label}</p>
      )}
    </div>
  );
}
