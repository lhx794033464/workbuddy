'use client';

import { cn } from '@/lib/utils';
import { Badge } from '@/components/ui/badge';

/** 语义状态类型 — 全项目统一 */
export type SemanticStatus =
  | 'online'       // 已上线 / 在线 / 成功
  | 'not_online'   // 未上线
  | 'accepted'     // 已验收
  | 'not_accepted' // 未验收
  | 'overdue'      // 超期 / 危险
  | 'delayed'      // 延期
  | 'version'      // 版本标签(信息)
  | 'dismissed';   // 已解散

/** 状态 → 视觉映射表 */
const statusMap: Record<SemanticStatus, { bg: string; text: string; dot: string; label: string }> = {
  online: {
    bg: 'bg-success/10',
    text: 'text-success',
    dot: 'bg-success',
    label: '已上线',
  },
  not_online: {
    bg: 'bg-destructive/10',
    text: 'text-destructive',
    dot: 'bg-destructive',
    label: '未上线',
  },
  accepted: {
    bg: 'bg-purple-100 dark:bg-purple-500/15',
    text: 'text-purple-700 dark:text-purple-300',
    dot: 'bg-purple-500',
    label: '已验收',
  },
  not_accepted: {
    bg: 'bg-muted',
    text: 'text-muted-foreground',
    dot: 'bg-muted-foreground/40',
    label: '未验收',
  },
  overdue: {
    bg: 'bg-destructive/10',
    text: 'text-destructive',
    dot: 'bg-destructive',
    label: '超期',
  },
  delayed: {
    bg: 'bg-warning/10',
    text: 'text-warning',
    dot: 'bg-warning',
    label: '延期',
  },
  version: {
    bg: 'bg-info/10',
    text: 'text-info',
    dot: 'bg-info',
    label: '', // 版本不显示默认文字，用实际版本号
  },
  dismissed: {
    bg: 'bg-muted',
    text: 'text-muted-foreground',
    dot: 'bg-muted-foreground/30',
    label: '已解散',
  },
};

interface StatusBadgeProps {
  /** 状态值 */
  status: SemanticStatus;
  /** 自定义显示文字(覆盖默认label) */
  children?: React.ReactNode;
  /** 显示圆点指示器 */
  showDot?: boolean;
  /** 仅显示圆点(用于列表左侧状态条) */
  dotOnly?: boolean;
  /** 尺寸 */
  size?: 'sm' | 'md' | 'lg';
  /** 自定义类名 */
  className?: string;
}

/**
 * 语义状态标签组件
 *
 * 统一项目中所有状态色彩的唯一来源:
 * - customers 页面: 上线状态、验收状态、超期标记
 * - 同步弹窗: 状态标签
 * - 所有新增页面应使用此组件
 *
 * @example
 * // 基础用法 — 自动匹配颜色和文字
 * <StatusBadge status="online" />
 * // 自定义文字
 * <StatusBadge status="version">星辰V3</StatusBadge>
 * // 圆点模式(列表左侧)
 * <StatusBadge status="online" dotOnly size="lg" />
 */
export function StatusBadge({
  status,
  children,
  showDot = false,
  dotOnly = false,
  size = 'md',
  className,
}: StatusBadgeProps) {
  const config = statusMap[status];
  if (!config) return null;

  const sizeClass = {
    sm: 'text-[10px] px-1.5 py-0',
    md: 'text-xs px-2 py-0.5',
    lg: 'text-sm px-2.5 py-1',
  };

  const dotSize = {
    sm: 'w-1 h-3',
    md: 'w-1.5 h-4 sm:h-6 lg:h-8',
    lg: 'w-2 h-12',
  };

  // 纯圆点模式
  if (dotOnly) {
    return (
      <div className={cn('rounded-full flex-shrink-0', config.dot, dotSize[size], className)} />
    );
  }

  return (
    <Badge
      variant="outline"
      className={cn(
        config.bg,
        config.text,
        'border-0 font-medium',
        sizeClass[size],
        className
      )}
    >
      {showDot && (
        <span className={cn('inline-block w-1.5 h-1.5 rounded-full mr-1.5', config.dot)} />
      )}
      {children || config.label}
    </Badge>
  );
}
