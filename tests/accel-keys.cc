/* SPDX-License-Identifier: GPL-2.0-or-later */

#include <gtest/gtest.h>

#include "actions.h"

namespace
{

TEST(AccelKeys, TextBoxKeepsOnlyEditingKeys)
{
	EXPECT_TRUE(accel_is_text_editing_key(GDK_KEY_f, static_cast<GdkModifierType>(0)));
	EXPECT_TRUE(accel_is_text_editing_key(GDK_KEY_space, GDK_SHIFT_MASK));
	EXPECT_TRUE(accel_is_text_editing_key(GDK_KEY_c, GDK_CONTROL_MASK));
	EXPECT_FALSE(accel_is_text_editing_key(GDK_KEY_q, GDK_CONTROL_MASK));
	EXPECT_FALSE(accel_is_text_editing_key(GDK_KEY_f, GDK_CONTROL_MASK));
	EXPECT_FALSE(accel_is_text_editing_key(GDK_KEY_F11, static_cast<GdkModifierType>(0)));
}

} // namespace
